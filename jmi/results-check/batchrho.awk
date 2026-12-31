# batchrho.awk -- prospective ranking of one model-recommended batch: Spearman
# rho (average ranks), exact two-sided permutation p and MAPE between the
# posterior-mean t180 archived when the batch was recommended and the measured
# t180 of its first prints. Needs spearman.awk. From the repository root:
#   jmi/results-check/batchrho.sh > jmi/results-check/batchrho.txt
# Arguments: -v B=<batch>, then the batch's print key, its archived
# predictions, and the per-specimen table. Only columns that precede the
# quoted free-text column of the print key are read.
FNR == 1 { file++; delete c; for (i = 1; i <= NF; i++) c[$i] = i; next }
file == 1 { trialof[$(c["print_id"])] = $(c["source_trial"]) + 0; next }
file == 2 { pred[$(c["trial_index"]) + 0] = $(c["pred_t180_mean"]) + 0; next }
file == 3 && $(c["print_no"]) == 1 && $(c["batch"]) == B && ($(c["specimen"]) in trialof) {
  t = trialof[$(c["specimen"])]
  if (t in pred) { n++; a[n] = pred[t]; b[n] = $(c["t180"]) + 0; tr[n] = t; nm[n] = $(c["specimen"]) }
}
END {
  for (i = 1; i <= n; i++) mape += abs(a[i] - b[i]) / b[i]
  printf "batch %d: n=%d rho=%.3f exact two-sided p=%.4f MAPE=%.1f%%\n", B, n, spearman(n, a, b), perm_p(n, a, b), 100 * mape / n
  for (i = 1; i <= n; i++) printf "  trial %d %s: predicted %.4f measured %.4f\n", tr[i], nm[i], a[i], b[i]
}
