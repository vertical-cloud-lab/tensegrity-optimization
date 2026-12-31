#!/usr/bin/env bash
# build_docx.sh -- write jmi/manuscript.docx, the editable Word copy that JMI
# asks for, from jmi/manuscript.tex. Run from the repository root after the
# PDF build (it reads jmi/manuscript.aux and jmi/supplementary.aux):
#
#   jmi/tools/build_docx.sh
#
# Steps: resolve every \ref, \eqref and \siref to its number from the .aux
# files; render the PDF figures to 300 dpi PNG (Word cannot show PDF
# figures); swap the author block for plain paragraphs that pandoc keeps;
# then pandoc (3.x) converts the LaTeX to DOCX with Word equations and
# tables, and citeproc formats the references with jmi/tools/jmi.csl.
# Needs pandoc, gawk, sed and pdftoppm (poppler).
set -euo pipefail
J=jmi
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
mkdir -p "$W/fig"

# 1. Label -> number rules from the two .aux files.
gawk 'match($0, /^\\newlabel\{([^}@]+)\}\{\{([^}]*)\}/, m) {
        gsub(/[\/&|]/, "\\\\&", m[2])
        printf "s|\\\\eqref{%s}|(%s)|g\ns|\\\\ref{%s}|%s|g\n", m[1], m[2], m[1], m[2] }' \
  "$J/manuscript.aux" > "$W/refs.sed"
gawk 'match($0, /^\\newlabel\{([^}@]+)\}\{\{([^}]*)\}/, m) {
        printf "s|\\\\siref{%s}|%s|g\ns|\\\\ref{si-%s}|%s|g\n", m[1], m[2], m[1], m[2] }' \
  "$J/supplementary.aux" >> "$W/refs.sed"

# 2. Figures as 300 dpi PNG, named after their LaTeX path.
gawk 'match($0, /\\includegraphics(\[[^]]*\])?\{([^}]+)\}/, m) { print m[2] }' \
  "$J/manuscript.tex" | while read -r p; do
  src="$J/$p"; [ -f "$src" ] || src="$p"
  out="$W/fig/$(echo "$p" | tr '/' '_' | sed 's/\.[a-z]*$//').png"
  case "$src" in
    *.pdf) pdftoppm -r 300 -png -singlefile "$src" "${out%.png}" ;;
    *)     cp "$src" "$out" ;;
  esac
  printf 's|{%s}|{fig/%s}|g\n' "$p" "$(basename "$out")" >> "$W/refs.sed"
done

# 3. Source for pandoc: refs resolved, figures swapped, author block replaced.
sed -f "$W/refs.sed" "$J/manuscript.tex" | gawk -v front="$J/tools/docx-front.tex" '
  /^\\author\{/ { skip = 1 }
  skip { if ($0 ~ /\}\}[ \t]*$/) skip = 0; next }
  /^\\maketitle/ { print; while ((getline l < front) > 0) print l; next }
  /^\\printbibliography/ { print "\\section*{References}"; print "REFSPLACEHOLDER"; next }
  /^\\begingroup/ && !done { drop = 1 }
  drop { if ($0 ~ /^\\endgroup/) { drop = 0; done = 1 }; next }
  { print }' > "$W/ms.tex"
cp "$J/references.bib" "$W/"
cp -r manuscript/tables "$W/tables-src"
for t in "$W"/tables-src/*.tex; do gawk -f "$J/tools/docx_tables.awk" "$t" > "$t.new" && mv "$t.new" "$t"; done
sed -i 's|\\input{\.\./manuscript/tables/|\\input{tables-src/|' "$W/ms.tex"
gawk -f "$J/tools/docx_tables.awk" "$W/ms.tex" > "$W/ms2.tex" && mv "$W/ms2.tex" "$W/ms.tex"

# 4. Convert. LaTeX goes to pandoc's native AST first, where the placeholder
# paragraph becomes the Div that citeproc fills, so the reference list sits
# under its own heading, before the Supplementary Materials section. The
# native step drops the document metadata, so the title is read from \title
# and passed back in; it becomes the first paragraph of the Word file.
TITLE=$(gawk '/^\\title\{/ { f = 1 } f { printf "%s ", $0 } f && /\}[ \t]*$/ { exit }' "$J/manuscript.tex" \
  | sed -e 's/^\\title{//' -e 's/}[[:space:]]*$//' -e 's/[[:space:]]\+/ /g')
[ -n "$TITLE" ] || { echo "build_docx.sh: no \\title found in $J/manuscript.tex" >&2; exit 1; }
(cd "$W" && pandoc ms.tex -f latex -t native -o ms.native \
   && gawk '{ sub(/Para \[ Str "REFSPLACEHOLDER" \]/, "Div ( \"refs\" , [] , [] ) []"); print }' \
        ms.native > ms2.native \
   && pandoc ms2.native -f native -t docx+native_numbering --number-sections --citeproc \
        --bibliography=references.bib --csl="$OLDPWD/$J/tools/jmi.csl" \
        --metadata link-citations=true --metadata title="$TITLE" -o manuscript.docx)
cp "$W/manuscript.docx" "$J/manuscript.docx"
echo "wrote $J/manuscript.docx"
