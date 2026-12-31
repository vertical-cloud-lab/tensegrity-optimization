# video.awk -- recompute the video-check numbers quoted in the JMI manuscript
# and Supplementary Note 8 from the issue #134 tracking committed at dff8299
# (rounds 4 to 7: the instrumented vertex re-tracked on 2026-12-05, its peak
# upward velocity after impact, and the center-of-mass analysis). Called by
# video.sh, which feeds the files in this order:
#   1 round6_specimen_summary.csv  (one row per filmed specimen)
#   2 round6_peak_per_clip.csv     (one row per filmed drop)
#   3 tip_rise_after_impact_per_clip.csv (round 4, same tracks)
#   4 round7_com_per_clip.csv      (center of mass, per filmed drop)
#   5 round4_window_5_25ms/specimen_summary.csv (round 4, the interim
#     measure: mean velocity over 5 to 25 ms after impact, same tracks)
#   6 the campaign's drop-results tables of batch 3, its second print and
#     batch 4 (t180 and e_rebound as the paper reports them)
# Needs gawk (asort). Spearman p-values are two-sided, from the t
# distribution with n - 2 degrees of freedom (as scipy.stats.spearmanr).

function rankavg(n, v, r,    i, j, k, idx, tmp, s) {
  for (i = 1; i <= n; i++) idx[i] = i
  for (i = 2; i <= n; i++) { tmp = idx[i]; j = i - 1
    while (j >= 1 && v[idx[j]] > v[tmp]) { idx[j+1] = idx[j]; j-- } idx[j+1] = tmp }
  i = 1
  while (i <= n) { j = i; while (j < n && v[idx[j+1]] == v[idx[i]]) j++
    s = (i + j) / 2; for (k = i; k <= j; k++) r[idx[k]] = s; i = j + 1 }
}
function pearson(n, a, b,    i, ma, mb, sab, saa, sbb) {
  ma = mb = sab = saa = sbb = 0
  for (i = 1; i <= n; i++) { ma += a[i]; mb += b[i] } ma /= n; mb /= n
  for (i = 1; i <= n; i++) { sab += (a[i]-ma)*(b[i]-mb); saa += (a[i]-ma)^2; sbb += (b[i]-mb)^2 }
  return sab / sqrt(saa * sbb)
}
function spearman(n, a, b,    ra, rb) { rankavg(n, a, ra); rankavg(n, b, rb); return pearson(n, ra, rb) }
# log Gamma (Lanczos, g = 7, n = 9)
function lgam(x,    c, s, t, i) {
  split("0.99999999999980993 676.5203681218851 -1259.1392167224028 771.32342877765313 " \
        "-176.61502916214059 12.507343278686905 -0.13857109526572012 " \
        "9.9843695780195716e-6 1.5056327351493116e-7", c, " ")
  x -= 1; s = c[1]
  for (i = 1; i < 9; i++) s += c[i+1] / (x + i)
  t = x + 7.5
  return 0.5 * log(2 * 3.141592653589793) + (x + 0.5) * log(t) - t + log(s)
}
# continued fraction of the regularized incomplete beta (Numerical Recipes)
function betacf(a, b, x,    m, m2, aa, c, d, del, h, qab, qap, qam) {
  qab = a + b; qap = a + 1; qam = a - 1; c = 1; d = 1 - qab * x / qap
  if (d < 1e-300 && d > -1e-300) d = 1e-300
  d = 1 / d; h = d
  for (m = 1; m <= 300; m++) { m2 = 2 * m
    aa = m * (b - m) * x / ((qam + m2) * (a + m2)); d = 1 + aa * d
    if (d < 1e-300 && d > -1e-300) d = 1e-300
    c = 1 + aa / c; if (c < 1e-300 && c > -1e-300) c = 1e-300
    d = 1 / d; h *= d * c
    aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2)); d = 1 + aa * d
    if (d < 1e-300 && d > -1e-300) d = 1e-300
    c = 1 + aa / c; if (c < 1e-300 && c > -1e-300) c = 1e-300
    d = 1 / d; del = d * c; h *= del
    if ((del - 1) < 3e-16 && (del - 1) > -3e-16) break }
  return h
}
function ibeta(a, b, x,    bt) {
  if (x <= 0) return 0; if (x >= 1) return 1
  bt = exp(lgam(a + b) - lgam(a) - lgam(b) + a * log(x) + b * log(1 - x))
  if (x < (a + 1) / (a + b + 2)) return bt * betacf(a, b, x) / a
  return 1 - bt * betacf(b, a, 1 - x) / b
}
# two-sided p of a correlation r over n pairs, t test with n - 2 df
function pval(r, n,    df, t) { df = n - 2
  if (r >= 1 || r <= -1) return 0
  t = r * sqrt(df / (1 - r * r))
  return ibeta(df / 2, 0.5, df / (df + t * t))
}
function median(n, v,    w, k) { for (k = 1; k <= n; k++) w[k] = v[k]; asort(w)
  return (n % 2) ? w[(n + 1) / 2] : (w[n / 2] + w[n / 2 + 1]) / 2 }
function mn(n, v,    k, m) { m = v[1]; for (k = 2; k <= n; k++) if (v[k] < m) m = v[k]; return m }
function mx(n, v,    k, m) { m = v[1]; for (k = 2; k <= n; k++) if (v[k] > m) m = v[k]; return m }
function rho_line(label, n, a, b,    r) { r = spearman(n, a, b)
  printf "%s: Spearman rho = %.3f, two-sided p = %.2g, n = %d\n", label, r, pval(r, n), n }

FNR == 1 { file++; delete col; for (i = 1; i <= NF; i++) col[$i] = i; next }

file == 1 {   # per specimen, round 6
  s = $col["specimen"]; ns++; S[ns] = s; idx[s] = ns
  nclip_sum[s] = $col["n_clips"]
  vi[ns] = $col["v_initial_down"]; vp[ns] = $col["v_peak_mean"]; ratio[ns] = $col["ratio_mean"]
  rsd[ns] = $col["ratio_sd"]
  carr[ns] = $col["carr_peak_mean"]; deg80[ns] = ($col["significant_deformation"] == "True")
  tsec[ns] = $col["t_second_ms_mean"]; dv[ns] = $col["in_dv_ms_mean"]
  carr_vi[ns] = $col["carr_v_initial_down"]
  tpk[ns] = $col["t_peak_mean"]; ctpk[ns] = $col["carr_t_peak_mean"]
  next }
file == 2 {   # per filmed drop, round 6
  nclips++; clips_of[$col["specimen"]]++
  rap[nclips] = $col["rise_after_peak_mm"]; ff[nclips] = $col["free_flight_rise_mm"]
  clipspec[nclips] = $col["specimen"]; ctp[nclips] = $col["t_peak_ms"]
  rclip[nclips] = $col["ratio_peak"]
  next }
file == 3 {   # rise after impact, round 4 (same tracks)
  nr++; rise[nr] = $col["rise_mm_by_75ms"]; risespec[nr] = $col["specimen"]; next }
file == 4 {   # center of mass, round 7
  nc++; ecom_s[$col["specimen"]] += $col["e_com"]; ecom_n[$col["specimen"]]++
  share_s[$col["specimen"]] += $col["carriage_share_of_com_peak"]; next }
file == 5 {   # round 4: the 20 ms window (vertical ratio and ratio of speeds)
  w_z[$col["specimen"]] = $col["ratio_z_mean"]; w_s[$col["specimen"]] = $col["ratio_mean"]; next }
file >= 6 {   # campaign drop-results tables
  camp_t180[$col["specimen"]] = $col["t180_mean"]; camp_e[$col["specimen"]] = $col["e_rebound_mean"]
  next }

END {
  g = 9.80665
  printf "# Video check of the rebound fraction (issue #134 tracking at dff8299)\n\n"
  minc = 99; maxc = 0
  for (k = 1; k <= ns; k++) { c = clips_of[S[k]]; if (c < minc) minc = c; if (c > maxc) maxc = c }
  n80 = 0; for (k = 1; k <= ns; k++) n80 += deg80[k]
  printf "specimens: %d (%d with theta = 80 deg, %d with 40 deg); filmed drops: %d (%d to %d per specimen)\n", \
    ns, n80, ns - n80, nclips, minc, maxc

  # arrival, peak and ratio
  for (k = 1; k <= ns; k++) { if (deg80[k]) { a80[++m80] = vp[k]; r80[m80] = ratio[k] } else { a40[++m40] = vp[k]; r40[m40] = ratio[k] } }
  sm = 0; for (k = 1; k <= ns; k++) sm += vi[k]
  printf "arrival speed of the vertex (per-specimen means): %.2f to %.2f m/s, mean %.2f m/s\n", mn(ns, vi), mx(ns, vi), sm / ns
  printf "peak upward speed after impact: %.2f to %.2f m/s (40 deg), %.2f to %.2f m/s (80 deg)\n", \
    mn(m40, a40), mx(m40, a40), mn(m80, a80), mx(m80, a80)
  printf "video ratio peak/arrival: %.3f to %.3f (all), %.3f to %.3f (40 deg), %.3f to %.3f (80 deg)\n", \
    mn(ns, ratio), mx(ns, ratio), mn(m40, r40), mx(m40, r40), mn(m80, r80), mx(m80, r80)
  printf "largest SD of the video ratio over the drops of one specimen: %.3f; largest ratio of any filmed drop: %.4f\n", \
    mx(ns, rsd), mx(nclips, rclip)

  # campaign values for the same specimens
  miss = 0
  for (k = 1; k <= ns; k++) { s = S[k]
    if (!(s in camp_e)) { miss++; continue }
    ce[k] = camp_e[s]; ct[k] = camp_t180[s]
    vb[k] = g * tsec[k] / 2000                      # ballistic hop speed, m/s
    hop[k] = 1000 * vb[k] * vb[k] / (2 * g)         # hop height, mm
    q_dv[k] = ce[k] / ratio[k]                      # campaign e_reb over video ratio
    eb_vi[k] = vb[k] / vi[k]; q_vi[k] = eb_vi[k] / ratio[k]
    num[k] = vp[k] / vb[k] }
  if (miss) printf "WARNING: %d specimens lack campaign values\n", miss
  printf "\n## Ballistic reading against the video\n"
  printf "campaign e_reb of these specimens: %.3f to %.3f\n", mn(ns, ce), mx(ns, ce)
  printf "ballistic hop speed g t_second / 2: %.3f to %.3f m/s; hop height %.1f to %.1f mm\n", \
    mn(ns, vb), mx(ns, vb), mn(ns, hop), mx(ns, hop)
  printf "video peak speed over ballistic hop speed: median %.1f (range %.1f to %.1f)\n", \
    median(ns, num), mn(ns, num), mx(ns, num)
  printf "campaign e_reb over video ratio: median %.2f (range %.2f to %.2f)\n", median(ns, q_dv), mn(ns, q_dv), mx(ns, q_dv)
  printf "ballistic ratio with the video arrival speed over video ratio: median %.2f (range %.2f to %.2f)\n", \
    median(ns, q_vi), mn(ns, q_vi), mx(ns, q_vi)
  rho_line("campaign e_reb vs video ratio", ns, ce, ratio)
  rho_line("ballistic ratio (video arrival speed) vs video ratio", ns, eb_vi, ratio)

  printf "\n## Video ratio against t180 (campaign stabilized means)\n"
  rho_line("video ratio vs t180, all", ns, ratio, ct)
  j = 0; for (k = 1; k <= ns; k++) if (!deg80[k]) { j++; x40[j] = ratio[k]; y40[j] = ct[k] }
  rho_line("video ratio vs t180, 40 deg only", j, x40, y40)
  rho_line("campaign e_reb vs t180, the same specimens", ns, ce, ct)
  printf "t180 of the 80 deg designs: "; j = 0
  for (k = 1; k <= ns; k++) if (deg80[k]) printf "%s%s %.3f", (j++ ? ", " : ""), S[k], ct[k]
  printf "\n"

  printf "\n## The interim measure (round 4): mean velocity over 5 to 25 ms after impact\n"
  miss = 0
  for (k = 1; k <= ns; k++) { s = S[k]
    if (!(s in w_z)) { miss++; continue }
    wz[k] = w_z[s]; ws[k] = w_s[s] }
  if (miss) printf "WARNING: %d specimens lack the interim measure\n", miss
  printf "interim video ratio, vertical velocities: %.3f to %.3f; ratio of speeds: %.3f to %.3f\n", \
    mn(ns, wz), mx(ns, wz), mn(ns, ws), mx(ns, ws)
  rho_line("campaign e_reb vs interim video ratio (vertical, as reported on issue #134)", ns, ce, wz)
  rho_line("campaign e_reb vs interim video ratio of speeds", ns, ce, ws)
  rho_line("interim video ratio of speeds vs t180 (as reported on issue #134)", ns, ws, ct)
  rho_line("interim video ratio (vertical) vs t180", ns, wz, ct)
  j = 0; for (k = 1; k <= ns; k++) if (!deg80[k]) { j++; xw40[j] = ws[k]; yw40[j] = ct[k]; zw40[j] = wz[k] }
  rho_line("interim video ratio of speeds vs t180, 40 deg only", j, xw40, yw40)
  rho_line("interim video ratio (vertical) vs t180, 40 deg only", j, zw40, yw40)

  printf "\n## Motion after impact\n"
  for (k = 1; k <= nr; k++) { if (deg80[idx[risespec[k]]]) ri80[++q80] = rise[k]; else ri40[++q40] = rise[k] }
  printf "rise of the vertex within 75 ms of impact, per filmed drop: %.1f to %.1f mm (40 deg), %.1f to %.1f mm (80 deg); median %.1f mm (all)\n", \
    mn(q40, ri40), mx(q40, ri40), mn(q80, ri80), mx(q80, ri80), median(nr, rise)
  for (k = 1; k <= nclips; k++) { if (deg80[idx[clipspec[k]]]) { p80[++u80] = rap[k]; f80[u80] = ff[k] } else { p40[++u40] = rap[k]; f40[u40] = ff[k] } }
  printf "rise after the velocity peak, per filmed drop: %.1f to %.1f mm (40 deg), %.1f to %.1f mm (80 deg); free flight from the peak would give %.0f to %.0f mm and %.0f to %.0f mm\n", \
    mn(u40, p40), mx(u40, p40), mn(u80, p80), mx(u80, p80), mn(u40, f40), mx(u40, f40), mn(u80, f80), mx(u80, f80)

  for (k = 1; k <= nclips; k++) { if (deg80[idx[clipspec[k]]]) tp80[++w80] = ctp[k]; else tp40[++w40] = ctp[k] }
  printf "time of the vertex peak after impact, per filmed drop: %.1f to %.1f ms (40 deg), %.1f to %.1f ms (80 deg)\n", \
    mn(w40, tp40), mx(w40, tp40), mn(w80, tp80), mx(w80, tp80)
  sm = 0; j = 0
  for (k = 1; k <= ns; k++) if (!deg80[k]) sm += vp[k] - carr[k]; else { j++; sdv[j] = vp[k] - carr[k]; sdt[j] = tpk[k] - ctpk[k] }
  printf "vertex peak minus carriage peak (specimen means): mean %+.2f m/s over the 40 deg specimens; %.2f to %.2f m/s on the 80 deg specimens, %.0f to %.0f ms after the carriage peak\n", \
    sm / (ns - n80), mn(j, sdv), mx(j, sdv), mn(j, sdt), mx(j, sdt)

  printf "\n## Carriage and base delta v\n"
  for (k = 1; k <= ns; k++) { d[k] = dv[k] - (carr_vi[k] + carr[k]); dvi[k] = dv[k] - vi[k] }
  printf "carriage peak upward speed (per-specimen means): %.2f to %.2f m/s\n", mn(ns, carr), mx(ns, carr)
  sm = 0; for (k = 1; k <= ns; k++) sm += d[k]; sm /= ns
  sd = 0; for (k = 1; k <= ns; k++) sd += (d[k] - sm)^2; sd = sqrt(sd / (ns - 1))
  printf "base delta v: %.2f to %.2f m/s; delta v - (carriage arrival + carriage peak) = %+.2f +/- %.2f m/s\n", \
    mn(ns, dv), mx(ns, dv), sm, sd
  sm = 0; for (k = 1; k <= ns; k++) sm += dvi[k]; printf "delta v - vertex arrival speed: mean %+.2f m/s\n", sm / ns

  printf "\n## Center of mass (round 7)\n"
  for (k = 1; k <= ns; k++) { s = S[k]; ec[k] = ecom_s[s] / ecom_n[s]; sh = share_s[s] / ecom_n[s]
    if (deg80[k]) { sh80 += sh; c80++ } else { sh40 += sh; c40++ } }
  printf "e_com (per-specimen means): %.3f to %.3f\n", mn(ns, ec), mx(ns, ec)
  rho_line("e_com vs t180, all", ns, ec, ct)
  j = 0; for (k = 1; k <= ns; k++) if (!deg80[k]) { j++; xc40[j] = ec[k]; yc40[j] = ct[k] }
  rho_line("e_com vs t180, 40 deg only", j, xc40, yc40)
  printf "carriage share of the center-of-mass peak speed: %.0f%% (40 deg), %.0f%% (80 deg)\n", 100 * sh40 / c40, 100 * sh80 / c80
}
