# bo-panel.awk -- data for the Bayesian-optimization panel of Fig. 1 (the
# Design step), drawn from scratch for the JMI version because the source of
# the earlier panel (figures/photos/overview/design-bo-panel.png) was never
# confirmed. Everything here is a synthetic one-dimensional illustration,
# not campaign data.
#
#   gawk -f bo-panel.awk   # writes bo-panel-curves.dat, bo-panel-obs.dat and
#                          # bo-panel-next.tex, which bo-panel.tex reads
#
# A Gaussian process with a squared-exponential kernel and a constant mean
# is conditioned on six noisy observations of a made-up function f(x) on
# [0, 12], and expected improvement (for minimization) is computed from the
# posterior. The observation noise values are fixed numbers, not random
# draws, so the output is identical on every machine.
function f(x) { return 0.45*cos(0.7*(x - 2.8)) + 0.12*sin(2.4*x) \
                       - 0.6*exp(-(x - 7.3)^2/0.7) }
function k(a, b) { return S2 * exp(-(a - b)^2 / (2 * ELL^2)) }
function Phi(z,   t, y, s) {               # standard normal CDF
  s = (z < 0) ? -1 : 1; z = (z < 0) ? -z : z
  t = 1 / (1 + 0.3275911 * z / sqrt(2))   # Abramowitz and Stegun 7.1.26
  y = 1 - (((((1.061405429*t - 1.453152027)*t) + 1.421413741)*t \
           - 0.284496736)*t + 0.254829592)*t * exp(-z*z/2)
  return 0.5 * (1 + s * y)
}
function phi(z) { return exp(-z*z/2) / sqrt(2*3.141592653589793) }
BEGIN {
  S2 = 0.55^2; ELL = 1.05; SN = 0.10      # kernel variance, length scale, noise sd
  n = split("1.0 2.8 4.6 6.0 8.8 10.8", X, " ")
  split("0.06 -0.08 0.05 -0.04 0.07 -0.05", E, " ")
  m0 = 0
  for (i = 1; i <= n; i++) { Y[i] = f(X[i]) + E[i]; m0 += Y[i] / n }
  # K + SN^2 I, then its Cholesky factor L (lower triangular)
  for (i = 1; i <= n; i++) for (j = 1; j <= n; j++)
    K[i, j] = k(X[i], X[j]) + (i == j ? SN^2 : 0)
  for (i = 1; i <= n; i++) for (j = 1; j <= i; j++) {
    s = K[i, j]; for (p = 1; p < j; p++) s -= L[i, p] * L[j, p]
    L[i, j] = (i == j) ? sqrt(s) : s / L[j, j]
  }
  # alpha = K^{-1} (y - m0) by forward and back substitution
  for (i = 1; i <= n; i++) { s = Y[i] - m0; for (p = 1; p < i; p++) s -= L[i, p] * z1[p]; z1[i] = s / L[i, i] }
  for (i = n; i >= 1; i--) { s = z1[i]; for (p = i + 1; p <= n; p++) s -= L[p, i] * al[p]; al[i] = s / L[i, i] }
  best = Y[1]; for (i = 2; i <= n; i++) if (Y[i] < best) best = Y[i]
  print "x f mu lo hi ei" > "bo-panel-curves.dat"
  eimax = -1
  for (g = 0; g <= 480; g++) {
    x = 12 * g / 480; mu = m0
    for (i = 1; i <= n; i++) { kv[i] = k(x, X[i]); mu += kv[i] * al[i] }
    # v = L^{-1} k_*, posterior variance = k(x,x) - v.v
    for (i = 1; i <= n; i++) { s = kv[i]; for (p = 1; p < i; p++) s -= L[i, p] * v[p]; v[i] = s / L[i, i] }
    var = S2; for (i = 1; i <= n; i++) var -= v[i]^2
    sd = (var > 1e-12) ? sqrt(var) : 1e-6
    zz = (best - mu) / sd; ei = (best - mu) * Phi(zz) + sd * phi(zz)
    if (ei > eimax) { eimax = ei; xnext = x }
    printf "%.4f %.5f %.5f %.5f %.5f %.6f\n", x, f(x), mu, mu - 2*sd, mu + 2*sd, ei > "bo-panel-curves.dat"
  }
  print "x y err" > "bo-panel-obs.dat"
  for (i = 1; i <= n; i++) printf "%.4f %.5f %.3f\n", X[i], Y[i], 2*SN > "bo-panel-obs.dat"
  printf "next sample at x = %.3f (EI = %.4f), best observed y = %.4f\n", xnext, eimax, best > "/dev/stderr"
  printf "\\def\\xnext{%.3f}\\def\\einext{%.5f}\n", xnext, eimax > "bo-panel-next.tex"
}
