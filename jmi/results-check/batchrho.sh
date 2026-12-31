#!/usr/bin/env bash
# Prospective ranking of each model-recommended batch (first prints) by the
# predictions archived when the batch was recommended, from the committed
# snapshot in manuscript/data/. Needs only gawk. Run from the repository root:
#   jmi/results-check/batchrho.sh > jmi/results-check/batchrho.txt
set -euo pipefail
here=jmi/results-check
d=manuscript/data
art=$d/pareto_rebound_index_variants_articles.csv
echo "# Archived posterior-mean t180 vs measured first-print t180: Spearman, exact two-sided permutation p, MAPE"
for pair in "2 round1" "3 round3" "4 round4"; do
  set -- $pair
  gawk -F, -v B="$1" -f $here/spearman.awk -f $here/batchrho.awk \
    "$d/t3-prism-bo-$2-print-key.csv" "$d/t3-prism-bo-$2-predictions.csv" "$art"
done
