# Results check before the JMI submission (2026-12-29)

Three questions decide what the *Journal of Materials Informatics* version of the paper can
claim. Every number below is recomputed from the committed snapshot in
[`manuscript/data/`](../../manuscript/data/) by [`run.sh`](run.sh) (gawk only), and its output is
[`results.txt`](results.txt). The video numbers of section 2 are recomputed by
[`video.sh`](video.sh) from the issue 134 tracking at `dff8299` (output
[`video.txt`](video.txt)), and the check of the integration re-analysis of 2026-12-31 by
[`integral.py`](integral.py) from `bf42428` (output [`integral.txt`](integral.txt)), and what a
mass for the unweighed seed specimen amdjwm would change by [`amdjwm.sh`](amdjwm.sh) (output
[`amdjwm.txt`](amdjwm.txt)). The ranking of each batch is recomputed by
[`batchrho.sh`](batchrho.sh), and the acquisition's reference point is read from the archived
optimizer states by [`refpoint.py`](refpoint.py). The replicate records are on the drop-test branch,
`copilot/add-drop-test-protocol-again` at `f6471ad`, in `data/drop-tests/1sne-checkin/`
(`README.md` and `ch5-fault-and-replicates.md`).

## 1. The best design (corny7) and the hypervolume

### What the 2026-10-17 copies show, and what they don't

Plate 1 of the replicate study printed three copies each of corny7 (trial 37), corny8 (trial 39)
and corny2 (trial 38) from the same print file as the first specimens. All nine copies were
dropped on 2026-10-17. Two recording faults hit that evening:

- **The base channel (CH5) was intermittent from 17:18 to 18:17.** 56 of the 70 captures in that
  hour hold no impact. Copies 1sne71 and 1sne72 (corny7) fall inside it and kept only 2 valid
  drops each.
- **The top sensor knocked against its seat on all six corny7 and corny8 sessions.** A knock reads
  $t_{180}$ high (+0.092 per unit of seat gauge within a session), and every one of those sessions
  fails the 1.145 seat gauge.

| corny7 specimen | valid drops | $t_{180}$ | seat gauge | note |
|---|--:|--:|--:|---|
| first print, 2026-09-14 (white PLA, 19.62 g) | 18 | **0.8031** | 0.98 | one print, one seating |
| copy 1sne71 (black PLA, 20.23 to 20.27 g) | 2 | 0.938 | 1.38 | both drops in the CH5-fault hour |
| copy 1sne72 | 2 | 0.972 | 2.01 | both drops in the CH5-fault hour |
| copy 1sne73 | 18 | 0.910 | 1.16 | full session; its 5 drops under the gauge cut read 0.904 |
| all 24 valid copy drops | 24 | 0.884 to 0.998 | | |
| copies corrected to gauge 1.03 (pooled slope) | | 0.882 to 0.906 | | a model-based sensitivity check |

**What they show:**

- No copy came near 0.803 on any drop. The cleanest reading is 0.90.
- The copies still attenuate ($t_{180} < 1$), and the design order corny7 < corny8 < corny2 holds
  under every reading.
- The corny7 to corny8 gap shrinks from 0.150 to about 0.03, inside the replicate plan's
  "collapses" branch.

**What they don't show:**

- They can't fix corny7's design value. Every corny7 session failed the seat gauge, and two of
  the three copies have 2 drops each.
- They can't say why the first print read low. The copies differ from it in PLA spool (black
  instead of white), mass (+0.6 g, +3 %), print job and test day. The generated print files are identical. The copies' print jobs were sliced with PLA
  at 220 °C and TPU at 235 °C (their job settings in Bambu's cloud, byu-vcl issue 623), not
  the planned 226 and 236 °C, but the first print's project as printed was not archived, so
  whether the two were printed alike is not known.
- The first print itself was never re-dropped. Plates 2 and 3 were printed but never dropped:
  testing stopped on 2026-10-19 when the base accelerometer's cable broke at the connector to its
  extension cable (issue 115; Marcus Madsen on PR #76, 2026-12-29), and no repair is
  recorded since.

**Reading for the paper:** 0.803 is a single-print value, and corny7's value is unconfirmed.
Read as indications rather than measurements, the copies say that the design attenuates, at
roughly 0.90 (0.88 to 0.94), which is level with the best seed specimen (6lhxfy, 0.893), not
10 % below it. If those readings hold, this is the third single-print extreme in the campaign to
regress on re-test, after drran7 (1.251 to 1.03 and 1.04) and drran8 (0.980 to 1.01 and 1.00).

**Update, 2026-12-30.** Marcus Madsen (PR #76, 2026-12-29) doubts that any plate-1 data is
usable, because the base accelerometer's cable was probably losing contact before it broke on
2026-10-19. In the recording, the cable's faults are confined to 17:18 to 18:17 on 2026-10-17
(`f6471ad:data/drop-tests/1sne-checkin/ch5-fault-and-replicates.md`). Before and after that
hour the base channel's peaks agree with the recorder's own peak detection (median difference
0.07 % before, 0.11 % after), and the velocity change of 1sne73 (median 5.37 m/s) lies inside
batch 4's range (5.33 to 5.47 m/s). Two corny7 copies have only fault-hour drops, and the third
(1sne73) fails the seat gauge, so every corny7 copy is compromised one way or the other. The
paper therefore calls corny7's value unconfirmed rather than not reproduced, and reads the
copies as indications, not measurements.

### Hypervolume with and without corny7

Reference $(t_{180}, I_\mathrm{reb}) = (1.35, 50\ \mathrm{mg})$, 35 first prints with both
objectives, as in the manuscript.

| scenario | HV after batch 4 | gain over the seed front (14.72) |
|---|--:|--:|
| as reported (corny7 at 0.803) | 23.02 | **+56.4 %** |
| corny7 at its copy readings, 0.895 to 0.910 (first-print $I_\mathrm{reb}$ kept) | 19.87 to 20.27 | **+35.0 to +37.7 %** |
| corny7 at 0.940 (mean of the three copy session means), or left out | 19.85 | **+34.9 %** |
| corny7 and corny6 both left out | 17.13 | **+16.4 %** (batch 4 adds nothing) |

- corny7 supplies 38 % of the reported gain, and corny7 and corny6 together 71 %. Both are
  single-seating values from batch 4. corny6 (0.911) has never been re-tested.
- With the optimizer's first-power objective $E_\mathrm{reb}$ at (1.35, 15 mJ): +64.7 % as
  reported, +46.1 % without corny7, +46.1 to +48.3 % with corny7 at its copy readings (0.895
  to 0.940), +27.0 % without both.
- **The percentage depends on the reference point far more than on corny7.** With the
  $t_{180}$ reference at 1.20, 1.10 or 1.00, the reported gain becomes +91 %, +170 % or
  +1,842 %, because the seed front barely reaches below those values. The paper should report
  absolute hypervolumes and the reference sensitivity, not a single percentage as a headline.

**Update, 2026-12-31: the unweighed seed specimen amdjwm** (Marcus's comment 50 on the
2026-12-29 draft). amdjwm ($t_{180}$ 0.9805, $e$ 0.0296) has no weighed mass, so every front
above leaves it out. [`amdjwm.sh`](amdjwm.sh) adds it to the seed batch at masses from 17.91
to 23.47 g and reruns the same gawk code (output [`amdjwm.txt`](amdjwm.txt)). At any mass in
the seed range (18.50 to 22.04 g, $I_\mathrm{reb}$ 16.2 to 19.3 mg) it replaces 6nheas on the
seed front, corny6 still dominates it, and the front after batch 4 is unchanged. The seed
hypervolume becomes 15.40 to 15.50, so the gain is **+48.6 to +49.5 %** (+56.4 % now),
**+28.1 to +28.9 %** without corny7 (+34.9 %), +28.1 to +31.6 % with corny7 at its copy readings,
+11.7 to +12.1 % without corny7 and corny6 (+16.4 %), and +56.6 to +58.9 % for $E_\mathrm{reb}$
(+64.7 %). Section 3.2 of the paper gives this in one sentence and Supplementary Note 12 in
full.

### Batch-4 prospective ranking survives

The archived batch-4 predictions rank the nine measured specimens at Spearman $\rho = 0.82$
(exact two-sided $p = 0.011$). With corny7 at its copy readings, $\rho = 0.80$ ($p = 0.014$, for
0.895 to 0.910) or 0.77 ($p = 0.021$, for 0.940). This is the campaign's most robust evidence
that the model learned something: it ranked untested designs before they were printed.

### The ranking of the other two batches, and the acquisition's reference point (2026-12-31)

Added for the final audits on PR #151.

- **All three prospective rankings** ([`batchrho.sh`](batchrho.sh), output
  [`batchrho.txt`](batchrho.txt)): the archived posterior-mean $t_{180}$ ranks the nine first
  prints with Spearman $\rho = 0.12$ ($p = 0.78$) for batch 2, 0.20 ($p = 0.61$) for batch 3 and
  0.82 ($p = 0.011$) for batch 4. The MAPEs are the paper's (14.4, 3.8 and 6.0%). Section 3.2 now
  gives all three.
- **The acquisition's reference point** ([`refpoint.py`](refpoint.py), output
  [`refpoint.txt`](refpoint.txt), read from the archived optimizer states at `65ff978` with no
  refit): the campaign set no objective thresholds and pinned no acquisition class. Ax inferred
  $(t_{180}, E_\mathrm{reb}) = (1.023, 14.70\ \mathrm{mJ})$ for the call that generated batch 2
  (`t3-prism-bo-ax-client-plate-7a048ee.json`, the state that chose the printed plate) and
  $(1.011, 6.19\ \mathrm{mJ})$ for the calls that generated batches 3 and 4 (`round3.json` and
  `round4.json`). The paper reports hypervolume at $(1.35, 15\ \mathrm{mJ})$ and
  $(1.35, 50\ \mathrm{mg})$, so Section 2.4 now says that the reported hypervolumes are not the
  quantity the acquisition maximized.
- **The log form.** Seven of the nine recorded acquisition values of the batch-2 call, and all
  nine of the batch-3 and batch-4 calls, are negative. A hypervolume improvement cannot be
  negative, so these are logarithms: the acquisition was qLogNEHVI, which is also what Ax 0.5.0
  selects for two objectives when no class is pinned (`choose_botorch_acqf_class`).
- **Two things to know about the trial numbers.** `round1.json` is a rerun of 2026-08-21 with
  printed mass as an input; its candidates were not printed, so the (1.011, 6.20 mJ) it records
  is not batch 2's. For batches 3 and 4 the generated trials (19 to 27, 28 to 36) were abandoned
  and attached again as the printed trials (28 to 36, 37 to 45) with the batch-wide filament
  point. The geometry is identical. The batch-3 infill was replaced by a Latin hypercube; the
  batch-4 infill is the acquisition's, rounded to 1%. Section 2.1 now says so.

## 2. The rebound index $I_\mathrm{reb} = m e^2$ (issue 134)

Read through Marcus's 2026-12-28 comment, the round-7 reply (`dff8299` on
`claude/issue-134-20261228-2039`), and Justin's corrected report and comment of 2026-12-30
(issue 134, comment 8212012595). [`video.sh`](video.sh) (gawk, with [`video.awk`](video.awk))
recomputes every video number in the paper (Sections 2.3 and 3.7, Supplementary Note 8) from the
round-6 and round-7 results at `dff8299`, and the interim measure of round 4 from the copy of its
results kept there in `results/round4_window_5_25ms/` (byte for byte the files committed at
`d86dd4e`); its output is [`video.txt`](video.txt). The first
tracking (2026-11-16, `4e4c0c2`) followed a neighboring vertex, so the paper no longer uses it.
Justin's comment says too few specimens were filmed to establish significance, so the paper
treats the video as suggestive.

**Since 2026-12-31 (Sterling's decision, PR #151, comment 8268308552) the paper draws no
reading about stiffness or compliance from the video.** It keeps one finding, that the top
vertex made no free-flight hop in any of the 81 filmed drops, so the rebound index is not a
validated measure of absorbed energy (Section 2.3, the limitations and the conclusions), and
reports the correlations below in Supplementary Note 8 only, as observations, with the
design-level numbers of [`video_design.py`](video_design.py) ([`video_design.txt`](video_design.txt)):
the 27 specimens are 18 designs, and five designs (one at 61.5° and four at 80°) carry the
trend with t180. The abstract, cover letter and graphical abstract no longer mention the video.
The bullets below record the earlier reading and are not what the paper says now:

- **Video of 27 specimens, three drops each, suggests that on this rig a low value mostly means
  a stiff specimen, not one that absorbs energy.** The bottom joints ride the carriage. A stiff
  specimen barely deforms, rides the carriage back up while the mat absorbs the impact, and
  scores low. A soft specimen deforms, isolates the top (lower $t_{180}$) and springs back, so it
  scores high. Video tip ratios fall as $t_{180}$ rises (Spearman $\rho = -0.65$, $p = 0.0002$,
  for the tip; $-0.72$ for the center of mass), but the four wide, high-twist designs carry most
  of the trend ($\rho = -0.44$, $p = 0.035$, among the other 23).
- **The campaign's timing-based $e$ does not clearly rank the specimens like the video.**
  Spearman $\rho = 0.37$ ($p = 0.055$) with the base $\Delta v$ and 0.42 ($p = 0.03$) with the
  video's arrival speed. The vertex makes no ballistic hop: its peak speed is a median 6.2 times
  the hop speed the timing implies. On the wide family the second event may be the cables
  snapping taut 40 to 55 ms after impact (replicate video, PR #97), not a landing.
- **The comparison depends on the rebound-speed measure.** The interim analysis of 2026-12-05
  (`d86dd4e`, issue 134 comment 7432543403) took the mean velocity over 5 to 25 ms after impact:
  $e$ against the video ratio of vertical velocities gives $\rho = 0.12$ ($p = 0.55$), and the
  video ratio against $t_{180}$ gives $\rho = -0.48$ ($p = 0.011$) as that analysis computed it,
  from the ratio of speeds (sideways motion included), or $-0.37$ ($p = 0.057$) from the ratio of
  vertical velocities that the peak measure uses. The peak gives 0.37 ($p = 0.055$) and $-0.65$
  ($p = 0.0002$). Justin asked for the peak because many specimens were still compressed during
  the window (2026-12-07) and because the peak is the closest the video gets to the ballistic
  model behind $e$ (2026-12-15). Neither measure clearly matches $e$ (Supplementary Note 8).
- **So the two objectives may pull against each other through stiffness,** and part of the
  front's growth (batch 2 almost entirely, on the $I_\mathrm{reb}$ axis) may have rewarded stiff,
  shock-amplifying specimens. Five of the nine batch-4 prints went to the tall corner the model
  predicted would rebound least; all five amplify.
- **The front and the hypervolume gain depend on how rebound is measured** (Supplementary
  Note 17, added 2026-12-31). Round 8 on issue 134 (`bf42428`) recomputed $e$ for every specimen
  by integrating the top accelerometer (CH4, first peak after impact, from the video arrival
  speed). [`integral.py`](integral.py) reproduces its fronts and gains from the committed CSVs.
  Of the five final members only corny7 and drran5 stay; the gain is 13.4% (13.2% with one
  arrival speed for every specimen) at (1.35, 3500 mg), against 56%. The integral ranks the 18
  filmed first prints like the video ($\rho = 0.84$; 0.69 without the four 80° designs), the
  campaign's index does not (0.39). Its weak points: 17 specimens take an assumed 4.62 m/s, and
  0.1 m/s of arrival speed moves $e$ by 0.028; the filmed arrival speeds vary 0.10 m/s between
  specimens but 0.014 m/s between clips and do not follow the base $\Delta v$; with every
  arrival speed uncertain by 0.10 m/s only corny7 and 6lhxfy stay on the front in nearly every
  draw and the gain spans 6.8 to 31.7%; the integral drifts (+2.9 G after the shock), so the
  first-peak rule decides which maximum counts (515 of 630 drops have a larger one within
  50 ms); the channels are AC-coupled, so the 1 G subtraction is uncertain (without it: ten
  members, 21.6%); corny9 ties corny7 (2970 ± 38 against 2972 ± 36 mg). The paper keeps the
  campaign on the timing-based rebound fraction that its batches were chosen with (batches 2
  to 4 minimized the first-power form $E_\mathrm{reb}$) and adds two sentences to the
  hypervolume paragraph and one to the limitations.
- **Marcus's open questions** (center of mass, $e > 1$, the integrated velocity at $r = 0.88$)
  are answered on issue 134; none of them rescues $I_\mathrm{reb}$ as an energy measure. The
  discussion there is still open, so the paper reports the index on the campaign's rebound
  fraction and keeps the limitation
  that it is not a validated measure of absorbed energy, without proposing a replacement.

## 3. Re-processing (J211 filter corner, wider rebound window): not run here

The committed data don't allow it, and this run can't execute the pipeline:

1. **The raw waveforms are not in the repository.** The per-drop captures (`<session>_Signal<k>.csv`,
   4 channels at 1.25 MHz over 100 ms, about 9 MB each) are on the lab's Box share. The
   repository holds only the TP4 series tables and Box id manifests
   (`data/drop-tests/<batch>-checkin/raw/<session>/box-ids.json` on the drop-test branch). The
   manifests cover the seed batch, batch 3 (all three prints), batch 4 and the replicate plate,
   but only **r2d2c1 and r2d2c2 of batch 2**; the other seven batch-2 sessions have no manifest
   anywhere in the repository. The 35 first-print sessions alone are about 1,350 captures
   (12 GB).
2. **The pipeline is Python** (`scripts/analysis/drop_test_campaign_analysis.py`, which takes its
   filter from `drop_test_abc123_blind_analysis.py`), and the action blocks Python, pip and
   make in this run.

What the re-processing would change, from what is already measured:

- **Filter corner:** on the one drop checked (Fig. 3 drop), $t_{180}$ is unchanged (1.045 both
  ways) and the CFC-1000 ratio rises from 1.204 to 1.287 (+7 %). So $t_{180}$ values should move
  little, but every seat gauge would rise and sessions near the 1.145 cut could change status.
- **Rebound window (15 to 70 ms):** four first-print values sit at an edge (r2d2c6, drran3 and
  corny4 within 0.7 ms of the start, holding the three lowest $I_\mathrm{reb}$; drran1 within
  0.9 ms of the end). Two of them (r2d2c6, drran3) are on the final front. Their direction of
  change is unknown, so the fronts and hypervolumes could move either way on the
  $I_\mathrm{reb}$ axis.
- None of this would change which designs the optimizer chose; those decisions were made on the
  values as processed then.

The re-processing needs a run that can execute Python with the Box share reachable, plus the
batch-2 manifests from whoever holds the r2d2c3 to r2d2c9 folders. The manuscript keeps the
current numbers and states both caveats.
