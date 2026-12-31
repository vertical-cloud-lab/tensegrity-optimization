# Issue #134, round 4 (superseded): velocity of the accelerometer tip from the drop videos

> **Superseded by round 5 (2026-12-07), see [`README.md`](README.md).** This is the round 4 write-up, unchanged except that its figure and file links point to commit `d86dd4e`, where they were made. Round 5 keeps everything here for the 23 40° designs. For the four 80° designs (corny6 to corny9) it replaces the 5 to 25 ms final window with a 6 ms window centred on the moment the specimen's shape is restored, which changes their final velocities and every comparison that uses them. Its summary tables are in [`results/round4_window_5_25ms/`](results/round4_window_5_25ms/).

Justin asked on [issue #134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134)
for the velocity of the top tip that houses the accelerometer, measured from
the slow-motion drop videos. The video velocities are then used to check the
accelerometer integration and the ballistic method of issue #94. There have
been four requests:

- **Round 1 (2026-11-16):** track the tip, compute its velocity before and
  after impact, compare the final/initial ratio with T180, and compare the
  integrated accelerometer with the video.
- **Round 2 (2026-11-16):** the video ratio against the ballistic ratio of
  issue #94, and the accelerometer integrated over the impact pulse only.
- **Round 3 (2026-12-03):** a check video of the tracking, the frames the
  perceived heights were measured on, and the ballistic ratio with the video
  initial velocity in place of the base Δv.
- **Round 4 (2026-12-05):** Justin found that rounds 1 to 3 tracked the wrong
  tip. The accelerometer cable is the small white one, not the dark cables in
  the background. He asked for the tip to be re-tracked and the comparisons
  redone, plus a new figure of m·(v_f/v_i)² against T180.

**Everything in this README is from the re-tracked tip (round 4).** The round
1 to 3 write-up is kept, unchanged, in
[`README_rounds1-3_upper_tip.md`](README_rounds1-3_upper_tip.md), with its
figures linked at commit `1b8e52d`, where they were made. Its summary tables
are in [`results/upper_tip_rounds1-3/`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/upper_tip_rounds1-3/).

## Round 4: the tip the white cable enters

### Which tip, and what changed

- **The tip.** In all 27 reference frames the small white cable enters the
  lowest of the left-hand (top) tips in the camera image. The camera is turned
  a quarter turn, so with the video upright this is the upper-left tip, as
  Justin noted. I could follow the cable to it in every frame, so the
  upper-left rule was never needed as a fallback. Rounds 1 to 3 tracked the
  upper of the left-hand tips in the image instead.
  - Check montage, old point (red dot) and new point (green ring) on each
    reference frame:
    [`annotation/round4_white_cable_tips.jpg`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/annotation/round4_white_cable_tips.jpg).
  - How the point is placed: [`pick_wired_tip.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/pick_wired_tip.py) and
    [How the tip is picked and tracked](#how-the-tip-is-picked-and-tracked).
- **On the 40° designs the new tip gives almost the same numbers** (23
  specimens: corny1 to corny5, drran1 to drran9, 2dran1 to 2dran9). The ratio
  changes by −0.003 on average (range −0.027 to +0.025), and the final vertical
  velocity by −0.02 m/s (range −0.12 to +0.11 m/s). See figure 13.
- **On the 80° designs (corny6 to corny9) the tip was hard to follow.** The
  middle top tip folds down over the wired tip within a few ms of impact. From
  about 9 to 20 ms after impact the two housings sit on top of each other in
  the image and look like one housing; they come apart again by about 24 ms.
  - The tracker of rounds 1 to 3 runs backward in time from the rest frame. It
    followed the wired tip back to the overlap, then came out of it on the
    middle tip and stayed there through free fall.
  - Round 4 adds a second pass that runs forward from free fall, starting on
    the wired tip. On these 12 clips the track is the forward pass up to the
    first frame where the two passes agree (5.8 to 8.5 ms after impact), and
    the backward pass after it.
  - **Through most of the final window (+5 to +25 ms) the tracked point is
    therefore on the two overlapping housings, not on the wired tip alone.**
    Their final velocities and ratios are less certain than the rest, so the
    figures circle them and the main statistics are also given for the 23
    40° designs alone. Figure 15 shows both passes.

### Results in short

- **27 specimens, 81 filmed drops,** as before: corny1 to corny9, drran1 to
  drran9, 2dran1 to 2dran9, 3 filmed drops each.
- **Initial speed of the tip: 4.49 to 4.87 m/s** (mean 4.62, SD 0.10 across
  specimens). Every drop is from 60 in, so most of this spread is scale error
  from the hand-marked heights and the tip's distance from the camera.
- **Final speed: 0.42 to 0.81 m/s, moving up** (0.42 to 0.70 m/s on the 40°
  designs).
- **Final/initial ratio: 0.088 to 0.178** (0.088 to 0.151 on the 40° designs).
  Repeat drops agree closely: the largest SD within a specimen is 0.029
  (corny7), and 0.017 on the 40° designs.
- **Ratio against T180: still negative, but weaker than with the old tip.**
  - All 27: Spearman ρ = −0.48 (p = 0.011), Pearson r = −0.39 (p = 0.044).
    The old tip gave ρ = −0.59.
  - 40° designs only: ρ = −0.44 (p = 0.038), Pearson r = −0.25 (p = 0.26).
  - corny9 has the highest ratio (0.178); corny7 dropped from 0.163 to 0.101,
    with the largest spread between drops (SD 0.029).
- **m·(v_f/v_i)² against T180: the same trend as the ratio.** Spearman
  ρ = −0.47 (p = 0.013); 40° designs only ρ = −0.43 (p = 0.042). The
  specimens weigh 19.2 to 20.6 g, so the mass changes the picture very little.
- **Integrating the accelerometer still overshoots,** slightly more than with
  the old tip.
  - Whole record: the integrated final vertical velocity is higher than the
    video's by 0.53 m/s on average (SD 0.20, range +0.14 to +0.93 m/s), about
    twice the video value (median ratio 2.06). As a ratio: integral 0.14 to
    0.33 against video 0.08 to 0.17, an overshoot of +0.11 ± 0.04.
  - 40° designs only: +0.58 ± 0.15 m/s.
  - Pulse only: +0.27 m/s on average, but with SD 0.41 m/s (range −0.78 to
    +0.83). The RMS error is 0.48 m/s against 0.56 m/s for the whole record.
- **The ballistic ratio is about a quarter of the video ratio and no longer
  ranks the specimens like it.** Ballistic/video has a median of 0.26 (range
  0.12 to 0.61). Spearman ρ between the two ratios is 0.12 (p = 0.55); with
  the old tip it was 0.52. With the video initial velocity in place of the
  base Δv, the median is 0.30.

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/02_ratio_vs_T180.png?raw=true)

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/12_mass_times_ratio_squared_vs_T180.png?raw=true)

- m is the specimen's mass from the issue #114 table
  ([`inputs/issue114_specimen_details.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/inputs/issue114_specimen_details.csv),
  column `mass_g`), and v_f/v_i is the same speed ratio as in figure 2. The
  mean and SD are over the 3 filmed drops of m·(v_f/v_i)² per drop. Values:
  [`results/mass_times_ratio_squared.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/mass_times_ratio_squared.csv),
  which also has the vertical-only version.
- Since every specimen hits at about the same speed, m·(v_f/v_i)² is
  proportional to the kinetic energy the tip's mass leaves with:
  ½·m·v_f² = ½·v_i²·m·(v_f/v_i)².

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/01_ratio_by_specimen.png?raw=true)

### Accelerometer integration against the video

As before, v0 for the integration is the specimen's mean video initial
velocity, and the integrated vertical axis is CH4 of the top sensor.

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/14_ratio_integral_vs_video.png?raw=true)

- **Figure 14 is the comparison as ratios:** the integrated final vertical
  velocity divided by the video initial velocity, against the video
  final/initial ratio. Because both share the same v_i, this is figures 3a
  and 7 divided by v_i.
- **Whole record (panel a):** every specimen is above the equality line. The
  integral ratio is 0.14 to 0.33; the video ratio 0.08 to 0.17. The two are
  not correlated (Pearson r = 0.24, p = 0.23).
- **Pulse only (panel b):** the average overshoot drops to +0.06, but the
  spread doubles and the correlation turns negative (r = −0.20). The 80°
  designs fall well below the line (−0.02 to 0.06). The other 23 are 0.06 to
  0.29, above the line except corny2 (0.06 against 0.08) and drran8 (on it).

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/03_final_velocity_integral_vs_video.png?raw=true)

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/07_final_velocity_pulse_only_vs_video.png?raw=true)

- **Pulse only, details:** the integral stops where CH4, smoothed over
  0.5 ms, falls below 10 % of its peak: 2.0 to 2.5 ms after impact (middle
  half of the drops). The error against the stop time is in panel c of
  figure 7. No stop time brings the RMS error below 0.39 m/s.

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/04_example_velocity_traces.png?raw=true)

### Ballistic method against the video

The ballistic method is the campaign's `e_rebound` from issue #94:
e_rebound = g·t_second / (2·Δv). t_second is the time from impact to the
largest burst on the top sensor 15 to 70 ms later, read as the tip landing
back. Δv is the integral of the base sensor (CH5) over the impact pulse. The
values are the campaign's own, per specimen, drops 3 to 20
([`inputs/ballistic/`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/inputs/ballistic/)).

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/06_ratio_ballistic_vs_video.png?raw=true)

- **Ratio (panel a):** the ballistic ratio is 0.014 to 0.063 against the video
  ratio's 0.08 to 0.17. Ballistic/video has a median of 0.26 (range 0.12 to
  0.61). The ranks barely agree: Spearman ρ = 0.12 (p = 0.55), and 0.17
  (p = 0.43) on the 40° designs. With the old tip it was 0.52, so that partial
  agreement came from the wrong tip.
- **Numerator (panel b):** g·t_second/2 is 0.08 to 0.34 m/s, below the video
  final velocity by 0.35 m/s on average (range 0.13 to 0.53 m/s).
- **Denominator (panel c):** the base Δv is the carriage's whole velocity
  change, arrival plus rebound, so it is larger than the video initial velocity
  (by 13.7 % on average). Compared like for like, Δv and the video's whole
  change (initial + final) differ by +0.12 m/s on average (SD 0.16), which is
  2.4 %. With the old tip it was 1.4 %.

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/11_ratio_ballistic_video_v0_vs_video.png?raw=true)

- **With the video initial velocity in place of Δv (figure 11):** each
  ballistic ratio rises by the factor Δv/v0, 1.05 to 1.19 (mean 1.14). The
  ballistic/video median becomes 0.30 (range 0.14 to 0.71), and Spearman
  ρ = 0.19 (p = 0.35). The gap is still all in the numerator: to match the
  video, g·t_second/2 would have to be a median 3.4 times larger.
- Using one v0 for all specimens (the mean of all 27, 4.62 m/s) changes each
  ballistic ratio by at most 5 %.
- Table: [`results/ballistic_video_v0_table.md`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/ballistic_video_v0_table.md);
  the ballistic and pulse-only table:
  [`results/ballistic_and_pulse_only_table.md`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/ballistic_and_pulse_only_table.md).

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/08_tip_height_after_impact.png?raw=true)

- **Where the tip goes after impact (figure 8):** the wired tip rises 13 to
  29 mm (median 18 mm) above where it was at impact, over the 40 to 60 ms
  after it, mostly getting back to its resting height. The ballistic model
  instead has the tip leave at impact and hop 0.3 to 6 mm under gravity alone.
- On the 80° designs (corny7 and corny9 in the figure), the jumps between
  about 5 and 30 ms are where the two housings overlap and come apart again
  (see above). The traces after that are on the wired tip.
- Per-clip rise: [`results/tip_rise_after_impact_per_clip.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/tip_rise_after_impact_per_clip.csv).

### The new tip against the old one

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/13_new_tip_vs_old_tip.png?raw=true)

- **40° designs:** the two tips give nearly the same ratio (new − old: mean
  −0.003, range −0.027 to +0.025) and final vertical velocity (mean −0.02 m/s,
  range −0.12 to +0.11). Both tips are on the same top triangle, so most of
  the old analysis holds for these 23 specimens.
- **Initial speed, panel b:** the two tips differ by up to 3 % (drran9: 4.49
  against 4.63 m/s), although in free fall the specimen moves as one body. The
  tips are at different distances from the camera, and the scale (mm per
  pixel) is one value per specimen. This is part of the scale error noted in
  the caveats; it cancels in the ratio.
- **80° designs:** the ratio changes by −0.017 on average (range −0.062 to
  +0.022), and the final vertical velocity by −0.11 m/s (range −0.31 to
  +0.07). Part of that is real (the top tilts after impact, so different tips
  move differently) and part is the overlap in the final window.

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/15_tracking_passes_80deg.png?raw=true)

- **Top panel:** the distance between the two passes on the 12 clips of the
  80° designs. It is about 80 px in free fall (the passes are on different
  housings). On 10 of the 12 clips it is zero from the join to 20 to 29 ms
  (both on the overlapping housings); on the other two, both corny7, the
  passes part at 9.5 and 11.7 ms, which is part of why corny7 varies most
  between drops. Then it is about 100 px (the backward pass on the wired tip,
  the forward pass on the middle tip). Join times:
  [`results/join_80deg_per_clip.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/join_80deg_per_clip.csv).
- **Bottom panel:** the spikes are the frames where a pass jumps from one
  housing to the other. Single-frame spikes in the final window are dropped
  before averaging (`n_post_glitches` in
  [`results/video_per_clip.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/video_per_clip.csv): 1 to 6 per clip
  on the 80° designs, 0 on the others).

### Tracking checks

- **Check video:** [`figures/09_tracking_check_clips.mp4`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/09_tracking_check_clips.mp4)
  (19 MB, 13 clips). It has the same 10 randomly chosen clips as round 3, so
  the two videos can be compared, plus one clip each of corny6, corny7 and
  corny8, so that all four 80° designs are in it.
  - **Red dot (white ring):** the stored track position for that frame, the
    position the velocities were computed from.
  - **Lower-left inset:** a 3× zoom around the dot.
  - **Black band above the frame:** the frame number, the time from impact,
    the velocity to the next frame, and whether that velocity is in the initial
    average, the final average, dropped as a glitch, or unused. On the 80°
    clips it also says which pass the point comes from.
  - **Playback:** 30 frames/s, 32 times slower than real time. The camera is
    turned a quarter turn, so the drop runs left to right.
  - **Before the first window:** while the tip crosses the light-grey
    background at the left of the frame, the dot can sit on a nearby strut.
    Those frames are not in either average
    ([`results/tracking_offpath_per_clip.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/tracking_offpath_per_clip.csv)).
    On the 80° clips the dot starts about 32 ms before impact, where the
    forward pass starts.
- **Inset grid of the 13 clips** (shaded column headers are the two windows):

![](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/09_tracking_check_insets.jpg?raw=true)

- **Check sheets for every specimen** (reference clip, 15 ms before impact, at
  impact and 15 ms after):
  [`figures/05_tracking_check_1.jpg`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/05_tracking_check_1.jpg),
  [`figures/05_tracking_check_2.jpg`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/05_tracking_check_2.jpg).
- **Height frames** (figure 10): the frames the perceived height was measured
  on, with the measured line, the tracked tip (red dot) and the round 1 to 3
  tip (grey cross):
  [`corny`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/10_perceived_height_corny.jpg),
  [`drran`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/10_perceived_height_drran.jpg),
  [`2dran`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/10_perceived_height_2dran.jpg), one file per specimen in
  [`figures/height_frames/`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/figures/height_frames/). The heights are
  unchanged from round 3.

### What I think of integrating the accelerometer now

The correct tip does not change the conclusion. For the velocity after
impact, integrating CH4 is not accurate enough: its error (about 0.5 m/s) is
as large as the answer (0.4 to 0.8 m/s).

- **The error did not come from comparing against the wrong tip.** Over all
  27 specimens the overshoot is +0.53 m/s, against +0.47 m/s with the old tip.
  On the 40° designs alone, where the new track is clean, it is
  +0.58 ± 0.15 m/s.
- **The reasons are the same as in rounds 1 and 2:**
  - the final velocity is a small difference of two large numbers (−4.6 m/s
    plus a change of about +5.2 m/s), so a few percent of error in the change
    is most of the answer;
  - CH4 keeps an offset after the shock, so the integral keeps climbing after
    the pulse while the tip slows down;
  - and stopping at the end of the pulse removes that drift but also misses
    the real change in the tip's velocity over the next tens of ms.
- **What integration does well:** the velocity change through the impact
  itself, to within a few percent.
- **Sensitivity to the video scale:** the integral starts from the video
  initial velocity, so a 1 % error in the video scale moves the integrated
  final velocity by about 0.05 m/s. The 3 % difference between the two tips'
  initial speeds (figure 13b) is that kind of error. It is too small to
  explain a 0.5 m/s overshoot.

## Table

Mean ± SD over the 3 filmed drops (video) and over drops 1 to 20
(accelerometer). T180 is the mean ± SD over drops 3 to 20 from the issue #114
every-specimen tables (branch `claude/issue-114-20261013-1726`, commit
`4874229`, copied to [`inputs/issue114_specimen_details.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/inputs/issue114_specimen_details.csv)).
corny6 to corny9 are the 80° designs, whose final velocities are less certain
(see above).

- [`results/specimen_summary.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/specimen_summary.csv): per specimen,
  including vertical and sideways components and the within-window SD.
- [`results/video_per_clip.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/video_per_clip.csv): per filmed drop.
- [`results/accel_integration_per_drop.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/accel_integration_per_drop.csv)
  and [`results/accel_pulse_only_per_drop.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/accel_pulse_only_per_drop.csv):
  per accelerometer drop.
- [`results/ratio_integral_vs_video.csv`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/ratio_integral_vs_video.csv):
  the ratios of figure 14.
- [`results/round4_ratio_table.md`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/round4_ratio_table.md): every
  ratio per specimen in one table (video, m·ratio², integral whole record and
  pulse only, ballistic with Δv and with the video initial velocity).

| specimen | clips | initial speed (m/s) | final speed (m/s) | final vertical (m/s, + up) | ratio final/initial | T180 | integral, final vertical (m/s) | integral, final 3-axis speed (m/s) |
|---|---|---|---|---|---|---|---|---|
| corny1 | 3 | 4.70 ± 0.02 | 0.528 ± 0.080 | 0.504 ± 0.096 | 0.112 ± 0.017 | 1.046 ± 0.003 | 1.031 ± 0.037 | 1.125 ± 0.050 |
| corny2 | 3 | 4.87 ± 0.01 | 0.515 ± 0.013 | 0.391 ± 0.021 | 0.106 ± 0.003 | 1.085 ± 0.003 | 0.675 ± 0.041 | 0.691 ± 0.037 |
| corny3 | 3 | 4.75 ± 0.01 | 0.462 ± 0.008 | 0.443 ± 0.014 | 0.097 ± 0.002 | 1.071 ± 0.001 | 0.974 ± 0.036 | 1.112 ± 0.042 |
| corny4 | 3 | 4.66 ± 0.03 | 0.542 ± 0.040 | 0.541 ± 0.041 | 0.117 ± 0.009 | 1.048 ± 0.003 | 1.020 ± 0.037 | 1.499 ± 0.058 |
| corny5 | 3 | 4.72 ± 0.01 | 0.564 ± 0.025 | 0.482 ± 0.009 | 0.119 ± 0.006 | 1.088 ± 0.010 | 0.853 ± 0.081 | 0.952 ± 0.140 |
| corny6 | 3 | 4.53 ± 0.02 | 0.634 ± 0.046 | 0.632 ± 0.045 | 0.140 ± 0.011 | 0.911 ± 0.018 | 0.794 ± 0.042 | 1.042 ± 0.053 |
| corny7 | 3 | 4.52 ± 0.01 | 0.454 ± 0.133 | 0.375 ± 0.107 | 0.101 ± 0.029 | 0.803 ± 0.003 | 0.616 ± 0.027 | 0.743 ± 0.028 |
| corny8 | 3 | 4.52 ± 0.01 | 0.569 ± 0.061 | 0.443 ± 0.054 | 0.126 ± 0.013 | 0.954 ± 0.003 | 0.703 ± 0.028 | 0.873 ± 0.047 |
| corny9 | 3 | 4.55 ± 0.01 | 0.812 ± 0.047 | 0.762 ± 0.036 | 0.178 ± 0.010 | 0.877 ± 0.004 | 0.899 ± 0.028 | 1.298 ± 0.027 |
| drran1 | 3 | 4.53 ± 0.02 | 0.586 ± 0.008 | 0.533 ± 0.006 | 0.129 ± 0.002 | 1.033 ± 0.002 | 1.100 ± 0.074 | 1.550 ± 0.059 |
| drran2 | 3 | 4.50 ± 0.01 | 0.467 ± 0.008 | 0.466 ± 0.008 | 0.104 ± 0.002 | 1.034 ± 0.001 | 1.062 ± 0.025 | 1.274 ± 0.023 |
| drran3 | 3 | 4.71 ± 0.01 | 0.488 ± 0.007 | 0.471 ± 0.012 | 0.104 ± 0.001 | 1.039 ± 0.001 | 1.005 ± 0.027 | 1.337 ± 0.028 |
| drran4 | 3 | 4.60 ± 0.01 | 0.563 ± 0.013 | 0.545 ± 0.019 | 0.122 ± 0.003 | 1.034 ± 0.002 | 1.119 ± 0.019 | 1.342 ± 0.018 |
| drran5 | 3 | 4.60 ± 0.01 | 0.497 ± 0.028 | 0.497 ± 0.028 | 0.108 ± 0.006 | 1.037 ± 0.002 | 0.976 ± 0.023 | 1.147 ± 0.028 |
| drran6 | 3 | 4.61 ± 0.01 | 0.510 ± 0.011 | 0.510 ± 0.011 | 0.111 ± 0.003 | 1.047 ± 0.004 | 1.059 ± 0.040 | 1.459 ± 0.030 |
| drran7 | 3 | 4.58 ± 0.05 | 0.553 ± 0.010 | 0.540 ± 0.018 | 0.121 ± 0.001 | 1.251 ± 0.010 | 1.155 ± 0.037 | 1.663 ± 0.063 |
| drran8 | 3 | 4.63 ± 0.01 | 0.701 ± 0.021 | 0.696 ± 0.019 | 0.151 ± 0.005 | 0.980 ± 0.005 | 1.107 ± 0.081 | 1.431 ± 0.112 |
| drran9 | 3 | 4.49 ± 0.01 | 0.529 ± 0.009 | 0.528 ± 0.009 | 0.118 ± 0.002 | 1.042 ± 0.001 | 1.192 ± 0.026 | 1.428 ± 0.035 |
| 2dran1 | 3 | 4.71 ± 0.00 | 0.517 ± 0.024 | 0.517 ± 0.024 | 0.110 ± 0.005 | 1.079 ± 0.004 | 1.196 ± 0.024 | 1.510 ± 0.034 |
| 2dran2 | 3 | 4.77 ± 0.01 | 0.419 ± 0.020 | 0.419 ± 0.020 | 0.088 ± 0.004 | 1.090 ± 0.006 | 1.111 ± 0.029 | 1.324 ± 0.038 |
| 2dran3 | 3 | 4.75 ± 0.04 | 0.494 ± 0.039 | 0.472 ± 0.036 | 0.104 ± 0.007 | 1.053 ± 0.004 | 0.918 ± 0.053 | 1.027 ± 0.049 |
| 2dran4 | 3 | 4.51 ± 0.01 | 0.568 ± 0.011 | 0.556 ± 0.021 | 0.126 ± 0.003 | 1.043 ± 0.003 | 1.489 ± 0.050 | 1.722 ± 0.060 |
| 2dran5 | 3 | 4.63 ± 0.02 | 0.433 ± 0.035 | 0.432 ± 0.035 | 0.093 ± 0.007 | 1.060 ± 0.001 | 1.226 ± 0.043 | 1.554 ± 0.033 |
| 2dran6 | 3 | 4.61 ± 0.04 | 0.496 ± 0.066 | 0.493 ± 0.064 | 0.107 ± 0.013 | 1.086 ± 0.020 | 1.064 ± 0.059 | 1.320 ± 0.098 |
| 2dran7 | 3 | 4.51 ± 0.02 | 0.500 ± 0.010 | 0.477 ± 0.010 | 0.111 ± 0.002 | 1.029 ± 0.002 | 1.272 ± 0.027 | 1.397 ± 0.033 |
| 2dran8 | 3 | 4.67 ± 0.00 | 0.643 ± 0.013 | 0.619 ± 0.013 | 0.138 ± 0.003 | 1.011 ± 0.001 | 1.145 ± 0.027 | 1.466 ± 0.037 |
| 2dran9 | 3 | 4.56 ± 0.01 | 0.427 ± 0.006 | 0.403 ± 0.002 | 0.094 ± 0.002 | 1.045 ± 0.002 | 1.153 ± 0.029 | 1.353 ± 0.027 |

## Specimens without results

- **No video at all (18):** the seed batch (6lhxfy, 6nheas, 9hhbkp, ajhby6,
  amdjwm, autv5r, bag26v, bpx68c, nvxsrv) and r2d2c1 to r2d2c9. Their Box
  manifests and check-in notes list no clips.
- **Video, but not tracked yet (18): dran31 to dran39 and the 1sne replicate
  batch.** Both were printed with black struts and filmed zoomed out. In round
  1 I was looking for a black cable and could not follow it to a tip. Now that
  the cable is known to be the small white one, and that it enters the
  upper-left tip (with the video upright) on every specimen checked, these
  batches can probably be tracked the same way; I have not done it yet. The
  frames are in [`annotation/untracked_*.jpg`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/annotation/).

## How the tip is picked and tracked

- **Clips.** Sony RX100 IV high-frame-rate clips at 959.04 frames/s (one frame
  every 1.043 ms), stored as 59.94 frame/s MP4s on the lab's Box share
  ([`box-ids/video/`](box-ids/video/)). The camera is turned a quarter turn,
  so "down" points to the right of the frame and the top of the specimen to
  the left.
- **Which tip** ([`pick_wired_tip.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/pick_wired_tip.py)). The tip the small
  white accelerometer cable enters, confirmed by eye on the last frame of one
  clip per specimen (specimen at rest on the carriage). To put the point at
  the same spot on that housing in every specimen, the 64 × 64 px patch around
  the round 1 to 3 point (the left end of the upper tip's housing) is matched
  against the region below it, and the lowest good match in the left-hand
  column of tips is taken. Result:
  [`annotations.json`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/annotations.json), key `tip`; the round 1 to 3 point is
  kept as `tip_upper_rounds1_3`.
- **Other clips of the same specimen** are matched to the reference clip by
  cross-correlating the specimen region of their last frames (correlation 0.98
  to 0.99, shifts of a few pixels). The region is the same as in rounds 1 to
  3, so the shifts are unchanged.
- **Backward pass** ([`track_tip.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/track_tip.py), function `track`). The
  key frames (every ~30th frame) locate the impact to within 30 frames. About
  260 full-size frames around it are read, and the tip is followed backward in
  time from the end of that window with normalized cross-correlation template
  matching and a sub-pixel peak fit. The template is the 64 × 64 px patch
  around the tip in the rest frame; when that matches poorly, a patch cut from
  the previous tracked frame is used instead (motion blur, or a tip that has
  twisted).
- **Forward pass (new in round 4;** `track_forward` in
  [`track_tip.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/track_tip.py), `stitch` in [`run_tracking.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/run_tracking.py)).
  It starts 32 frames before the tip first comes within 15 px of its final
  position (about 33 ms before impact, in free fall). There it searches only
  within 25 px of the wired tip's resting height in the frame, where no other
  top tip is (the middle tip is 75 px or more away). It then follows the tip
  forward in time the same way.
- **Joining the passes.** The passes are compared over the forward pass's
  first 10 frames.
  - If they agree to within 3 px there, the backward pass is on the wired tip
    in free fall and is the track, as in rounds 1 to 3. This is the case for
    all 69 clips of the 40° designs.
  - If not (all 12 clips of the 80° designs, about 80 px apart), the track is
    the forward pass up to the first frame where the passes agree, and the
    backward pass from there on. Frames before the forward pass starts are
    left out.
- **Tracks:** [`results/tracks/`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/results/tracks/). Each track CSV has the
  joined track (`x_px`, `y_px`, `ncc`, `source`) and both passes (`x_bwd`,
  `y_bwd`, `x_fwd`, `y_fwd`).

## How velocity is computed

The formula from the request:

v = (pixel displacement × true height [m]) / (frame interval [s] × perceived height [px])

- **Frame interval:** 1/959.04 s, from `captureFps` in the Sony XML sidecars.
- **Pixel displacement:** the tracked tip's movement from one frame to the
  next. The vertical part (along the drop) and the in-plane sideways part are
  kept separately; "speed" is the length of the two together.
- **True height:** the overall printed height of the design, from the bottom
  of the bottom joints to the top of the accelerometer housings, taken from
  the design's STL files (branch `claude/issue-98-20260821-0103`,
  `bo/per-specimen-stls/`; [`inputs/design_heights_from_stl.json`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/inputs/design_heights_from_stl.json)).
  The design key's `H_mm` is the distance between the top and bottom node
  planes and leaves out 20 to 22 mm of joints and housings, so it does not
  match what the camera sees. Using `H_mm` would make every velocity 19 to
  25 % lower; the ratio would not change.
- **Perceived height:** in the rest frame, from the outer end of the top tips
  to the outer edge of the bottom joints where they meet the carriage, marked
  by hand to about ±5 px on 300 to 420 px (±2 to 3 %). This gives 0.24 to
  0.29 mm per pixel.

## How the impact and the two windows are placed

- **Impact time (t50):** the moment the tip's downward velocity has dropped to
  half of its free-fall value, interpolated between frames. Only frames within
  120 px of the tip's rest position are searched. The new tracks put t50 within
  1 frame of the round 1 to 3 tracks on every clip.
- **Initial velocity:** mean over t50 − 25 ms to t50 − 5 ms (19 to 20 frames).
  Frames more than 25 % away from the window median are dropped first.
- **Final velocity:** mean over t50 + 5 ms to t50 + 25 ms. Single-frame spikes
  more than 1 m/s from their neighbours are dropped first (`n_post_glitches`).
- **The 5 ms gaps** keep the sharp change itself out of both averages: the
  tip's velocity goes from −4.6 to about 0 m/s within about 3 ms of t50.
- **Ratio:** final speed / initial speed, from the window-averaged velocities.
  The vertical-only version, −(final vertical) / (initial vertical), is also in
  the tables (`ratio_z`); figures 6, 11 and 14 use it, because the ballistic
  method and CH4 only see vertical motion.

## How the accelerometer is integrated

[`velocity_analysis.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/velocity_analysis.py), function `accel_drop`;
pulse only in [`ballistic_and_short_window.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/ballistic_and_short_window.py).

- **Data.** Every drop (1 to 20) of each tracked specimen: the 50 kHz
  waveforms rebuilt from the TP4 captures on Box
  ([`fetch_waveforms.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/d86dd4e/analysis/issue-134-video-velocity/fetch_waveforms.py), the issue #114 recipe). The
  three axes of the top sensor are CH2, CH3 and CH4, with CH4 along the drop.
- **Integration.** v(t) = v0 + ∫ a dt, trapezoidal, from the first sample of
  the record. g is taken off the vertical axis, since an accelerometer reads
  0 g in free fall.
- **Initial value.** v0 points straight down. Its size is the specimen's mean
  video initial velocity, carried forward in free fall from the middle of the
  video's initial window to the first sample of the record. The record starts
  about 2.5 ms before t50, when the pulse has already begun.
- **Whole record.** t50 and the final window are found on the integrated
  vertical velocity exactly as on the video, and the final velocity is the
  mean over t50 + 5 to t50 + 25 ms.
- **Pulse only.** Vertical axis only, from the first sample to where CH4,
  smoothed over 0.5 ms, falls below 10 % of its peak; the velocity there is
  taken as the final velocity.
- **Comparison.** Per specimen: the mean of the 20 integrated drops against
  the mean of the 3 filmed drops. The drran and 2dran clips were filmed at
  random drops, so a drop-by-drop pairing is not available for every clip.

## Caveats

- **80° designs.** Through most of their final window the wired tip overlaps
  the middle tip in the image (see above). Their final velocities, ratios and
  m·(v_f/v_i)² are less certain than the rest. A later window, after the
  housings have come apart (from about 25 ms), would avoid the overlap but
  would not be the velocity just after the impact.
- **Scale.**
  - The perceived height is hand-marked (±2 to 3 %), and the true height is
    the design value from the STL, not a caliper measurement.
  - Lens distortion and depth are not corrected. The tips are at different
    distances from the camera: the two tips' initial speeds differ by up to
    3 % on the same specimen (figure 13b).
  - The ratio does not depend on any of this. The integrated final velocity
    does, by about 0.05 m/s per 1 % of scale error.
- **Free fall in the video.** A parabola fitted to the tip's path over the
  20 ms before impact gives less than 1 g in round 1 (median 0.43 g). The mean
  over the window is the velocity at its middle, 15 ms before impact, whatever
  the acceleration.
- **The tracked point is the outside of the housing, not the sensor.** On the
  soft 80° designs the top tilts as it folds, so the housing's edge and the
  sensor inside it move a little differently.
- **Video and accelerometer comparisons are per specimen, not per drop.** The
  integrated drops (1 to 20) are not the same drops as the 3 filmed ones. The
  integrated values vary little from drop to drop (SD 0.02 to 0.08 m/s).

## Reproduce

```bash
pip install numpy scipy pandas matplotlib opencv-python-headless imageio-ffmpeg
python fetch_waveforms.py --raw /tmp/drop-raw --batches corny drran 2dran   # accelerometer CSVs -> _cache/
# clips: download the MP4s listed in box-ids/video/*.json into /tmp/vid/<batch>/
# (the drran files are named "drranN - K.MP4" on Box; rename them to drranN-K.MP4)
python pick_wired_tip.py --videos /tmp/vid        # round 4: tip the white cable enters -> annotations.json
python run_tracking.py --videos /tmp/vid          # tracks (both passes, joined) -> results/tracks/
python velocity_analysis.py                       # tables -> results/
python make_figures.py                            # figures 1 to 4
python ballistic_and_short_window.py              # figures 6 to 8, ballistic and pulse-only tables
python ballistic_video_vinit.py                   # figure 11
python round4_figures.py                          # figures 12 to 15
python qa_montage.py --videos /tmp/vid            # check sheets (figure 5)
python tracking_check_video.py --videos /tmp/vid  # check video and inset grid (figure 9)
python perceived_height_frames.py --videos /tmp/vid  # height frames (figure 10)
```
