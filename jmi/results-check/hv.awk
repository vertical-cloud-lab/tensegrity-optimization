# 2-D dominated hypervolume (both objectives minimized) of the points in
# arrays x[1..n], y[1..n] against reference (rx, ry). Returns HV.
function hv2(n, x, y, rx, ry,    i, j, k, m, px, py, t, front, nf, last) {
  m = 0
  for (i = 1; i <= n; i++) if (x[i] < rx && y[i] < ry) { m++; px[m] = x[i]; py[m] = y[i] }
  # insertion sort by x then y
  for (i = 2; i <= m; i++) { tx = px[i]; ty = py[i]; j = i - 1
    while (j >= 1 && (px[j] > tx || (px[j] == tx && py[j] > ty))) { px[j+1] = px[j]; py[j+1] = py[j]; j-- }
    px[j+1] = tx; py[j+1] = ty }
  # sweep: keep points whose y is below every earlier y
  nf = 0; last = ry
  for (i = 1; i <= m; i++) if (py[i] < last) { nf++; fx[nf] = px[i]; fy[nf] = py[i]; last = py[i] }
  t = 0
  for (i = 1; i <= nf; i++) { nx = (i < nf) ? fx[i+1] : rx; t += (nx - fx[i]) * (ry - fy[i]) }
  return t
}
