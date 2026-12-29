# Usage: gawk -F, -v RX=1.35 -v RY=50 -v YCOL=me2_mg -v DROP="corny7" -v SUB="corny7=0.904" -f hv.awk -f hv_scenarios.awk articles.csv
NR == 1 { for (i = 1; i <= NF; i++) col[$i] = i; next }
$(col["print_no"]) == 1 && $(col["me2_mg"]) != "" {
  s = $(col["specimen"]); b = $(col["batch"]) + 0
  if (index(" " DROP " ", " " s " ") > 0) next
  n++; sp[n] = s; bt[n] = b; X[n] = $(col["t180"]) + 0; Y[n] = $(col[YCOL]) + 0
}
END {
  # optional substitution "name=value" on t180
  if (SUB != "") { split(SUB, kv, "="); for (i = 1; i <= n; i++) if (sp[i] == kv[1]) X[i] = kv[2] + 0 }
  for (B = 1; B <= 4; B++) {
    k = 0; delete xx; delete yy
    for (i = 1; i <= n; i++) if (bt[i] <= B) { k++; xx[k] = X[i]; yy[k] = Y[i] }
    h[B] = hv2(k, xx, yy, RX, RY)
    printf "after batch %d: n=%d HV=%.4f gain_vs_seed=%+.1f%%\n", B, k, h[B], 100 * (h[B] / h[1] - 1)
  }
}
