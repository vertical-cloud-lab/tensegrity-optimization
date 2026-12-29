FNR == NR { if (FNR > 1) { split($0, f, ","); trialof[f[1]] = f[3] } next }
FILENAME ~ /predictions/ { if (FNR > 1) { split($0, f, ","); pred[f[3]] = f[19] } next }
FNR == 1 { for (i = 1; i <= NF; i++) c[$i] = i; next }
$(c["print_no"]) == 1 && $(c["batch"]) == 4 { meas[trialof[$(c["specimen"])]] = $(c["t180"]) + 0; name[trialof[$(c["specimen"])]] = $(c["specimen"]) }
END {
  n = 0; for (t = 37; t <= 45; t++) { n++; a[n] = pred[t] + 0; b[n] = meas[t]; nm[n] = name[t] }
  printf "as measured: rho=%.3f exact two-sided p=%.4f\n", spearman(n, a, b), perm_p(n, a, b)
  for (k = 1; k <= n; k++) if (nm[k] == "corny7") { keep = b[k]; split(ALT, vals, " ")
    for (v in vals) { b[k] = vals[v] + 0; printf "corny7=%s: rho=%.3f exact p=%.4f\n", vals[v], spearman(n, a, b), perm_p(n, a, b) } b[k] = keep }
}
