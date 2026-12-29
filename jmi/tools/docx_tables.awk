# docx_tables.awk -- simplify LaTeX tables so that pandoc can read them for
# the Word copy (jmi/tools/build_docx.sh). In each tabular column spec it
# drops @{...} separators and turns siunitx S[...] columns into c; it deletes
# \cmidrule lines' rules, which pandoc prints as text; and it turns the
# abstract environment into a heading so that Word keeps JMI's order (title,
# authors, abstract); and it writes siunitx ranges as "a to b unit", as the
# PDF prints them. Cell contents are otherwise untouched.
function spec(s,   out, i, c, depth, j) {
  out = ""; i = 1
  while (i <= length(s)) {
    c = substr(s, i, 1)
    if (c == "@" || c == "!" || c == ">" || c == "<") {   # skip @{...} etc.
      i++; depth = 0
      do { c = substr(s, i, 1); if (c == "{") depth++; else if (c == "}") depth--; i++ } while (depth > 0 && i <= length(s))
      continue
    }
    if (c == "S") {                                       # S or S[...]
      out = out "c"; i++
      if (substr(s, i, 1) == "[") { j = index(substr(s, i), "]"); i += j }
      continue
    }
    if (c == "p" || c == "m" || c == "b") {               # p{width}
      j = i + 1; depth = 0
      do { c = substr(s, j, 1); if (c == "{") depth++; else if (c == "}") depth--; j++ } while (depth > 0 && j <= length(s))
      out = out substr(s, i, j - i); i = j; continue
    }
    out = out c; i++
  }
  return out
}
{
  line = $0
  while (match(line, /\\begin\{tabular\}\{/)) {
    pre = substr(line, 1, RSTART + RLENGTH - 1); rest = substr(line, RSTART + RLENGTH)
    depth = 1; k = 0
    for (k = 1; k <= length(rest) && depth > 0; k++) {
      c = substr(rest, k, 1); if (c == "{") depth++; else if (c == "}") depth--
    }
    s = substr(rest, 1, k - 2)
    printf "%s%s}", pre, spec(s)
    line = substr(rest, k)
  }
  gsub(/\\cmidrule(\([a-z]*\))?\{[0-9]+-[0-9]+\}/, "", line)
  gsub(/\{table\*\}/, "{table}", line); gsub(/\{figure\*\}/, "{figure}", line)
  line = gensub(/\\multicolumn\{([0-9]+)\}\{(@\{\})?([lcr])(@\{\})?\}/, "\\\\multicolumn{\\1}{\\3}", "g", line)
  # siunitx ranges read "18.50 to 22.04 g" in the PDF; pandoc would print an
  # en dash, which the repository style does not allow.
  line = gensub(/\\SIrange\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}/, "\\1 to \\\\SI{\\2}{\\3}", "g", line)
  line = gensub(/\\numrange\{([^}]*)\}\{([^}]*)\}/, "\\1 to \\2", "g", line)
  # The PDF sets percent without a space (DeclareSIUnit in the preamble);
  # pandoc would put one in, so write the number and the sign directly.
  line = gensub(/\\SI\{([^}]*)\}\{\\percent\}/, "\\1\\\\%", "g", line)
  # \paragraph is a run-in heading without a number in the PDF; pandoc would
  # number it (3.2.0.1) under --number-sections.
  gsub(/\\paragraph\{/, "\\paragraph*{", line)
  if (line ~ /^\\begin\{abstract\}/) line = "\\section*{Abstract}"
  if (line ~ /^\\end\{abstract\}/) line = ""
  print line
}
