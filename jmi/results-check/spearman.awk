# rank with average ties: input arrays v[1..n]; output r[1..n]
function rankavg(n, v, r,    i, j, k, idx, tmp, s) {
  for (i = 1; i <= n; i++) idx[i] = i
  for (i = 2; i <= n; i++) { tmp = idx[i]; j = i - 1; while (j >= 1 && v[idx[j]] > v[tmp]) { idx[j+1] = idx[j]; j-- } idx[j+1] = tmp }
  i = 1
  while (i <= n) { j = i; while (j < n && v[idx[j+1]] == v[idx[i]]) j++
    s = (i + j) / 2; for (k = i; k <= j; k++) r[idx[k]] = s; i = j + 1 }
}
function pearson(n, a, b,    i, ma, mb, sab, saa, sbb) {
  for (i = 1; i <= n; i++) { ma += a[i]; mb += b[i] } ma /= n; mb /= n
  for (i = 1; i <= n; i++) { sab += (a[i]-ma)*(b[i]-mb); saa += (a[i]-ma)^2; sbb += (b[i]-mb)^2 }
  return sab / sqrt(saa * sbb)
}
function spearman(n, a, b,    ra, rb) { rankavg(n, a, ra); rankavg(n, b, rb); return pearson(n, ra, rb) }
# exact two-sided permutation p for Spearman (no ties assumed in b ranks), n <= 10
function perm_p(n, a, b,    ra, rb, obs, i, c, cnt, tot, P, tmp, rr, j, t) {
  rankavg(n, a, ra); rankavg(n, b, rb); obs = pearson(n, ra, rb)
  for (i = 1; i <= n; i++) { P[i] = rb[i]; c[i] = 1 }
  tot = 1; cnt = (abs(pearson(n, ra, P)) >= abs(obs) - 1e-12) ? 1 : 0
  i = 2
  while (i <= n) {
    if (c[i] < i) { if (i % 2 == 1) j = 1; else j = c[i]
      tmp = P[j]; P[j] = P[i]; P[i] = tmp
      tot++; if (abs(pearson(n, ra, P)) >= abs(obs) - 1e-12) cnt++
      c[i]++; i = 2 } else { c[i] = 1; i++ } }
  return cnt / tot
}
function abs(x) { return x < 0 ? -x : x }
