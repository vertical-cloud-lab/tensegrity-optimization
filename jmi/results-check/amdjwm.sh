#!/usr/bin/env bash
# What a weighed mass for amdjwm would change (Marcus's comment 50 on the JMI
# draft; main text Section 3.2 and Supplementary Note 12). amdjwm completed a
# seed session but was never weighed, so every front and hypervolume in the
# paper leaves it out. This script adds it to the seed batch at a range of
# masses and recomputes the hypervolumes with the same gawk code as run.sh.
# Needs only gawk. Run from the repository root:
#   jmi/results-check/amdjwm.sh > jmi/results-check/amdjwm.txt
set -euo pipefail
here=jmi/results-check
d=manuscript/data
art=$d/pareto_rebound_index_variants_articles.csv
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

# amdjwm's stabilized means (99 drops) from the seed-batch results.
read -r T E < <(gawk -F, 'NR == 1 { for (i = 1; i <= NF; i++) c[$i] = i; next }
  $1 == "amdjwm" { print $(c["t180_mean"]), $(c["e_rebound_mean"]) }' \
  $d/t3-prism-bo-batch-drop-results.csv)
echo "# amdjwm: t180 = $T, e_reb = $E, no weighed mass"
gawk -v e="$E" 'BEGIN { printf "# I_reb = 1000 m e^2 = %.4f mg per gram of mass\n", 1000 * e * e }'
gawk -F, 'NR > 1 && $3 == 1 && $4 == 1 && $5 != "" { n++; if (n == 1 || $5 < lo) lo = $5; if ($5 > hi) hi = $5 }
  END { printf "# weighed seed specimens: %d, %.2f to %.2f g\n", n, lo, hi }' "$art"

# The articles table with amdjwm appended as a seed first print of mass $1
# (E_reb = e m g h with g = 9.80665 m/s^2 and h = 1.524 m, as in the table).
with_amdjwm() {
  gawk -F, -v OFS=, -v m="$1" -v t="$T" -v e="$E" '
    { print }
    NR == 1 { for (i = 1; i <= NF; i++) col[i] = $i; nf = NF }
    END {
      v["specimen"] = "amdjwm"; v["design"] = "amdjwm"; v["batch"] = 1; v["print_no"] = 1
      v["m_g"] = m; v["t180"] = t; v["e"] = e
      v["E_reb_mJ"] = sprintf("%.4f", e * m / 1000 * 9.80665 * 1.524 * 1000)
      v["me_g"] = sprintf("%.5f", m * e); v["me2_mg"] = sprintf("%.4f", 1000 * m * e * e)
      v["source"] = "amdjwm-assumed-mass"
      for (i = 1; i <= nf; i++) printf "%s%s", (col[i] in v ? v[col[i]] : ""), (i < nf ? OFS : ORS)
    }' "$art"
}
hv() { local f=$1; shift; gawk -F, "$@" -f $here/hv.awk -f $here/hv_scenarios.awk "$f"; }
# Members of the front after batch B (both objectives minimized).
front() { gawk -F, -v B="$2" -v YCOL="$3" '
  NR == 1 { for (i = 1; i <= NF; i++) c[$i] = i; next }
  $(c["print_no"]) == 1 && $(c["me2_mg"]) != "" && $(c["batch"]) <= B {
    n++; s[n] = $(c["specimen"]); x[n] = $(c["t180"]) + 0; y[n] = $(c[YCOL]) + 0 }
  END { out = ""
    for (i = 1; i <= n; i++) { dom = 0
      for (j = 1; j <= n; j++) if (j != i && x[j] <= x[i] && y[j] <= y[i] && (x[j] < x[i] || y[j] < y[i])) dom = 1
      if (!dom) out = out " " s[i] }
    print "front after batch " B ":" out }' "$1"; }

for m in none 17.91 18.50 20.23 22.04 23.47; do
  if [ "$m" = none ]; then
    f=$art; echo; echo "## amdjwm left out (as in the paper)"
  else
    f=$tmp/art_$m.csv; with_amdjwm "$m" > "$f"
    echo; echo "## amdjwm at $m g: $(gawk -v m="$m" -v e="$E" 'BEGIN { printf "I_reb %.2f mg", 1000 * m * e * e }')"
  fi
  front "$f" 1 me2_mg; front "$f" 4 me2_mg
  echo "### (t180, I_reb) reference (1.35, 50 mg)"
  hv "$f" -v RX=1.35 -v RY=50 -v YCOL=me2_mg
  echo "without corny7: $(hv "$f" -v RX=1.35 -v RY=50 -v YCOL=me2_mg -v DROP=corny7 | tail -1)"
  echo "without corny7 and corny6: $(hv "$f" -v RX=1.35 -v RY=50 -v YCOL=me2_mg -v DROP="corny7 corny6" | tail -1)"
  for v in 0.895 0.904 0.910 0.940; do
    echo "corny7 at $v: $(hv "$f" -v RX=1.35 -v RY=50 -v YCOL=me2_mg -v SUB="corny7=$v" | tail -1)"
  done
  echo "### (t180, E_reb) reference (1.35, 15 mJ)"
  hv "$f" -v RX=1.35 -v RY=15 -v YCOL=E_reb_mJ | sed -n '1p;4p'
  echo "without corny7: $(hv "$f" -v RX=1.35 -v RY=15 -v YCOL=E_reb_mJ -v DROP=corny7 | tail -1)"
  echo "### Other t180 coordinates of the reference (50 mg): as measured / without corny7 / corny7 at 0.904"
  for rx in 1.00 1.10 1.20; do
    echo "t180 $rx: $(hv "$f" -v RX=$rx -v RY=50 -v YCOL=me2_mg | sed -n '1p;4p' | tr '\n' ' ')"
    echo "          $(hv "$f" -v RX=$rx -v RY=50 -v YCOL=me2_mg -v DROP=corny7 | tail -1) / $(hv "$f" -v RX=$rx -v RY=50 -v YCOL=me2_mg -v SUB=corny7=0.904 | tail -1)"
  done
done
