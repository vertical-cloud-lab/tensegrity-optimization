#!/usr/bin/env bash
# Recompute the video-check numbers of the JMI manuscript (Section 2.3,
# Section 3.7) and Supplementary Note 8 from the issue #134 tracking
# committed at dff8299 (branch claude/issue-134-20261228-2039): the
# instrumented top vertex as re-tracked in round 4 (2026-12-05), the peak
# upward velocity of round 6 (2026-12-15) and the center of mass of round 7
# (2026-12-28). It also recomputes the interim measure of round 4, the mean
# velocity over the 20 ms window from 5 to 25 ms after impact, from the copy
# of its results kept at dff8299 in results/round4_window_5_25ms/ (the same
# files, byte for byte, as committed at d86dd4e and reported on issue #134 on
# 2026-12-05). The campaign's t180 and e_rebound come from the drop-results
# tables committed with the same analysis. Needs git and gawk. From the
# repository root:
#   jmi/results-check/video.sh > jmi/results-check/video.txt
set -euo pipefail
C=dff8299d44ae8dd2e7ddbbacfb39cf4857d3a23c
A=analysis/issue-134-video-velocity
here=jmi/results-check
t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
git cat-file -e "$C^{commit}" 2>/dev/null || git fetch -q origin claude/issue-134-20261228-2039
for f in results/round6_specimen_summary.csv results/round6_peak_per_clip.csv \
         results/tip_rise_after_impact_per_clip.csv results/round7_com_per_clip.csv; do
  git show "$C:$A/$f" > "$t/$(basename "$f")"
done
git show "$C:$A/results/round4_window_5_25ms/specimen_summary.csv" > "$t/round4_window_summary.csv"
for b in round3 round3-reprint round4; do
  git show "$C:$A/inputs/ballistic/t3-prism-bo-$b-drop-results.csv" > "$t/$b.csv"
done
gawk -F, -f $here/video.awk "$t/round6_specimen_summary.csv" "$t/round6_peak_per_clip.csv" \
  "$t/tip_rise_after_impact_per_clip.csv" "$t/round7_com_per_clip.csv" \
  "$t/round4_window_summary.csv" \
  "$t/round3.csv" "$t/round3-reprint.csv" "$t/round4.csv"
