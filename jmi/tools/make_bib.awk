# make_bib.awk -- write jmi/references.bib from manuscript/references.bib and
# the references added for the JMI version (jmi/tools/new-refs.bib).
#
#   gawk -f jmi/tools/make_bib.awk jmi/tools/journal-abbreviations.tsv \
#        jmi/tools/new-refs.bib manuscript/references.bib > jmi/references.bib
#
# For every @article it
#   * expands the two journal-name strings of arxiv/journal-strings.bib,
#   * adds shortjournal = {ISO 4 abbreviation} from the TSV when the entry
#     has none (JMI asks for abbreviated journal names), and
#   * rewrites journal = {arXiv preprint arXiv:NNNN.NNNNN} as
#     journal = {arXiv} with the identifier in pages, which is how JMI's
#     own preprint example reads ("arXiv 2024, arXiv:2401.00044").
#   * turns a -- dash inside a title into a hyphen and a spaced --- into a
#     colon (the repository style allows no en or em dashes, even in titles).
# Keys already written are skipped, so the first file wins on a clash.
BEGIN { FS = "\t"; str["jmd"] = "Journal of Mechanical Design"
        str["jam"] = "Journal of Applied Mechanics" }
FNR == 1 { file++ }
file == 1 { abbr[$1] = $2; next }
/^@/ {
  flush()
  key = $0; sub(/^@[A-Za-z]+\{/, "", key); sub(/,.*$/, "", key)
  skip = (key in seen); seen[key] = 1
  n = 0; isarticle = ($0 ~ /^@[Aa][Rr][Tt][Ii][Cc][Ll][Ee]\{/)
  hasshort = 0; jname = ""; haspages = 0
  buf[++n] = $0; inentry = 1; next
}
inentry {
  line = $0
  if (line ~ /^[ \t]*title[ \t]*=/ || (intitle && line !~ /^[ \t]*[a-z]+[ \t]*=/)) {
    intitle = 1; line = gensub(/ ---?( |$)/, ":\\1", "g", line); gsub(/---?/, "-", line)
    line = gensub(/ (\xe2\x80\x94|\xe2\x80\x93) /, ": ", "g", line); gsub(/\xe2\x80\x94|\xe2\x80\x93/, "-", line)
  } else intitle = 0
  if (line ~ /^[ \t]*shortjournal[ \t]*=/) hasshort = 1
  if (line ~ /^[ \t]*pages[ \t]*=/) haspages = 1
  if (line ~ /^[ \t]*journal[ \t]*=/) {
    v = line; sub(/^[ \t]*journal[ \t]*=[ \t]*/, "", v); sub(/,[ \t]*$/, "", v)
    if (v in str) { v = str[v]; line = "  journal = {" v "}," }
    else { sub(/^\{/, "", v); sub(/\}$/, "", v) }
    jname = v
    if (v ~ /^arXiv preprint arXiv:/) {
      id = v; sub(/^arXiv preprint /, "", id)
      line = "  journal = {arXiv},"; arxivid = id
    } else arxivid = ""
  }
  buf[++n] = line
  if (line ~ /^}/) { flush() }
  next
}
{ if (!inentry) print }
function flush(   i) {
  if (!inentry) return
  if (!skip) {
    if (n > 1 && buf[n-1] !~ /,[ \t]*$/) buf[n-1] = buf[n-1] ","
    for (i = 1; i < n; i++) print buf[i]
    if (isarticle && arxivid != "" && !haspages) print "  pages = {" arxivid "},"
    if (isarticle && !hasshort && jname != "" && arxivid == "" && (jname in abbr))
      print "  shortjournal = {" abbr[jname] "},"
    print buf[n]
  }
  inentry = 0; n = 0; arxivid = ""
}
