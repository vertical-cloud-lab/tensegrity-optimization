#!/usr/bin/env bash
# Recompute every number in jmi/results-check/README.md from the committed
# snapshot in manuscript/data/. Needs only gawk. Run from the repository root:
#   jmi/results-check/run.sh > jmi/results-check/results.txt
set -euo pipefail
here=jmi/results-check
d=manuscript/data
art=$d/pareto_rebound_index_variants_articles.csv
hv() { gawk -F, "$@" -f $here/hv.awk -f $here/hv_scenarios.awk "$art"; }

echo "# Hypervolume, (t180, I_reb = m e^2) at reference (1.35, 50 mg), 35 first prints"
echo "## A. As reported"; hv -v RX=1.35 -v RY=50 -v YCOL=me2_mg
echo "## B. Without corny7"; hv -v RX=1.35 -v RY=50 -v YCOL=me2_mg -v DROP=corny7
echo "## C. Without corny7 and corny6"; hv -v RX=1.35 -v RY=50 -v YCOL=me2_mg -v DROP="corny7 corny6"
for v in 0.895 0.904 0.910 0.940; do
  echo "## D. corny7 t180 set to its plate-1 copy reading $v (first-article I_reb kept)"
  hv -v RX=1.35 -v RY=50 -v YCOL=me2_mg -v SUB="corny7=$v" | tail -1
done
echo
echo "# Same, with the optimizer's first-power form E_reb at reference (1.35, 15 mJ)"
echo "## A"; hv -v RX=1.35 -v RY=15 -v YCOL=E_reb_mJ | sed -n '1p;4p'
echo "## B"; hv -v RX=1.35 -v RY=15 -v YCOL=E_reb_mJ -v DROP=corny7 | tail -1
echo "## C"; hv -v RX=1.35 -v RY=15 -v YCOL=E_reb_mJ -v DROP="corny7 corny6" | tail -1
for v in 0.895 0.904 0.910 0.940; do
  echo "## D ($v)"; hv -v RX=1.35 -v RY=15 -v YCOL=E_reb_mJ -v SUB="corny7=$v" | tail -1
done
echo
echo "# Reference-point sensitivity (I_reb reference 50 mg): all / without corny7 / corny7 = 0.904"
for rx in 1.00 1.10 1.20 1.35; do
  echo "## t180 reference $rx"
  hv -v RX=$rx -v RY=50 -v YCOL=me2_mg | sed -n '1p;4p'
  hv -v RX=$rx -v RY=50 -v YCOL=me2_mg -v DROP=corny7 | tail -1
  hv -v RX=$rx -v RY=50 -v YCOL=me2_mg -v SUB="corny7=0.904" | tail -1
done
echo
echo "# Batch-4 prospective ranking: archived posterior-mean t180 vs measured, Spearman, exact two-sided p"
gawk -F, -v ALT="0.895 0.904 0.910 0.940" -f $here/spearman.awk -f $here/b4rho.awk \
  $d/t3-prism-bo-round4-print-key.csv $d/t3-prism-bo-round4-predictions.csv "$art"
