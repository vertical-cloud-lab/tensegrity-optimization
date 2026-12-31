# Issue #134: velocity of the accelerometer tip from the drop videos

Justin asked on [issue #134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134)
for the velocity of the top tip that houses the accelerometer, measured from
the slow-motion drop videos. The video velocities are then used to check the
accelerometer integration and the ballistic method of issue #94. There have
been five requests:

- **Round 1 (2026-11-16):** track the tip, compute its velocity before and
  after impact, compare the final/initial ratio with T180, and compare the
  integrated accelerometer with the video.
- **Round 2 (2026-11-16):** the video ratio against the ballistic ratio of
  issue #94, and the accelerometer integrated over the impact pulse only.
- **Round 3 (2026-12-03):** a check video of the tracking, the frames the
  perceived heights were measured on, and the ballistic ratio with the video
  initial velocity in place of the base Δv.
- **Round 4 (2026-12-05):** the tip the small white accelerometer cable
  enters was re-tracked (rounds 1 to 3 tracked the wrong tip), the
  comparisons were redone, and m·(v_f/v_i)² against T180 was added.
- **Round 5 (2026-12-07):** Justin noted that the final window (5 to 25 ms
  after impact) catches many specimens while they are still compressed. For
  the specimens that deform significantly, the final velocity is now taken
  over a short window centred on the moment the specimen is back to its
  original shape. Everything else is kept as before, and every figure and
  table is redone.

> **Superseded by round 6 (2026-12-15):** the final velocity is now the peak upward velocity after impact, for every specimen. See [`README.md`](README.md). This file is the round 5 write-up as it was; its figures (2, 3, 6 to 8, 11, 12, 14 and 16 to 19) and the tables it links are unchanged by round 6.

**Everything in this README is round 5.** The round 4 write-up is kept in
[`README_round4_window_5_25ms.md`](README_round4_window_5_25ms.md) and its
summary tables in [`results/round4_window_5_25ms/`](results/round4_window_5_25ms/);
the round 1 to 3 write-up is in
[`README_rounds1-3_upper_tip.md`](README_rounds1-3_upper_tip.md).

## Round 5: final velocity once the shape is restored

### Which specimens deform significantly

- **How deformation is measured.** The specimen's bottom joints sit on the
  carriage, and the carriage moves as one rigid body. I tracked a patch of the
  carriage in all 81 clips ([`track_carriage.py`](track_carriage.py)), so the
  distance from the carriage to the wired tip along the drop direction is the
  specimen's height at that tip in every frame. The compression is that height
  compared with the same height in the clip's last frame, where the specimen
  is at rest on the carriage. Details:
  [How the compression is measured](#how-the-carriage-is-tracked-and-the-compression-measured).
- **Only the four 80° designs deform significantly** (figure 16).
  - corny6 to corny9 are compressed by 6.3 to 15.9 mm at the peak (median
    clip of each specimen), 7 to 18 % of their height. Through the round 4
    final window (5 to 25 ms) they are still compressed by 2 to 15 mm.
  - The 23 40° designs (corny1 to corny5, drran1 to drran9, 2dran1 to
    2dran9) peak at 1.9 mm or less, 2.4 % of their height or less. They move
    by about ±2 mm around their rest shape and keep the 5 to 25 ms window, as
    Justin asked.
  - The threshold is 3 mm at the peak. Nothing falls between 1.9 and 6.3 mm,
    so any threshold in that range picks the same four specimens.

![](figures/16_compression_all_specimens.png)

### The moment the shape is restored, and the new window

- **Restored moment:** after the compressed phase (the last time within 45 ms
  of impact that the compression is above 1.5 mm), the first time the
  compression is back to zero, interpolated between frames. It is 28.0 to
  41.6 ms after impact: corny9 at 28.7 ms, corny6 at 33.4 ms, corny8 at
  40.3 ms and corny7 at 40.6 ms (means of the 3 filmed drops; the drops of
  each specimen agree within 1.6 ms).
- **New final window:** 6 ms centred on that moment (about 6 frame-to-frame
  velocities), from Justin's suggested range of 3 to 10 ms. The window
  sensitivity is below.
- **The overlap of the two top housings is no longer in the final window.**
  On the 80° designs the middle tip folds over the wired tip after impact,
  and in round 4 the tracked point was on the two overlapping housings
  through most of the 5 to 25 ms window. The housings separate (the two
  tracking passes part) 9.5 to 29.1 ms after impact, and every new window
  starts at least 3.5 ms after that, so the new windows are on the wired tip
  alone, as Justin expected.
- **What the velocity does around that moment** (figure 17, bottom row): the
  tip speeds up while the specimen extends and is fastest (1.4 to 2.2 m/s)
  0.6 to 6.2 ms before the shape is restored. Within 4 to 7 ms of that peak it
  has slowed below 0.6 m/s, as the top overshoots its rest shape: the specimen
  then stretches by up to 1.9 to 5.0 mm. The 6 ms window spans part of that
  slow-down, so its mean depends on where exactly the window sits. See the
  sensitivity check below.

![](figures/17_restored_window_80deg.png)

### Check video

- **Video:** [`figures/19_restored_window_clips.mp4`](figures/19_restored_window_clips.mp4)
  (8.9 MB, 71 s). It has all 12 clips that got the new window: the 3 filmed
  drops of corny6, corny7, corny8 and corny9.
  - **Red dot:** the tracked point of the wired tip (the stored track, the
    same positions the velocities are computed from).
  - **Cyan square:** the tracked point of the carriage.
  - **Yellow line:** where the wired tip would be if the specimen had its rest
    shape, given where the carriage is. A dot to the right of the line means
    the specimen is compressed; the dot on the line means the shape is
    restored.
  - **Strip under the frame:** the compression and the tip's vertical
    velocity against time, with the round 4 window (grey, 5 to 25 ms), the
    round 5 window (green) and a red cursor.
  - **Playback:** 20 frames/s, 48 times slower than real time, from 8 ms
    before impact to 15 ms after the restored moment. The frame at the
    restored moment is held for 1 s. A title card before each clip gives the
    round 4 and round 5 final velocities and ratios.
- **Still summary** (each clip at impact, 15 ms after it, at the restored
  moment and 10 ms later):

![](figures/19_restored_window_frames.jpg)

### Results in short

- **The 23 40° designs are unchanged** from round 4: final speed 0.42 to
  0.70 m/s, ratio 0.088 to 0.151.
- **The 80° designs now leave much faster:**

| specimen | final speed, round 4 (m/s) | final speed, round 5 (m/s) | ratio, round 4 | ratio, round 5 |
|---|---|---|---|---|
| corny6 | 0.634 | 1.354 | 0.140 | 0.299 |
| corny7 | 0.454 | 1.053 | 0.101 | 0.233 |
| corny8 | 0.569 | 0.670 | 0.126 | 0.148 |
| corny9 | 0.812 | 1.297 | 0.178 | 0.285 |

- **The repeat drops agree:** the largest SD of the ratio within an 80°
  specimen is 0.025 (corny8).
- **Ratio against T180 is much stronger:** Spearman ρ = −0.65 (p = 0.0003),
  Pearson r = −0.75 (p = 7 × 10⁻⁶), all 27 specimens. Round 4 gave ρ = −0.48.
  The 80° designs have the lowest T180 and now the highest ratios. Without
  them (40° designs only) it is unchanged: ρ = −0.44 (p = 0.038).
- **m·(v_f/v_i)² against T180:** Spearman ρ = −0.64 (p = 0.0003), Pearson
  r = −0.72.
- **Integrating the accelerometer still overshoots.** Over the same windows,
  the integrated final vertical velocity is higher than the video's by
  +0.56 ± 0.16 m/s (range +0.28 to +0.93 m/s), about twice the video value
  (median 2.08 as a ratio). On the 80° designs it is +0.46 m/s, on the 40°
  designs +0.58 m/s. The two now rank the specimens alike (Pearson r = 0.75
  between the ratios, against 0.24 in round 4), because the 80° designs are
  high in both.
- **Pulse only:** +0.20 m/s on average, but SD 0.55 m/s (range −1.15 to
  +0.83). On the 80° designs it is −0.93 m/s: the pulse ends 2 ms after
  impact, long before the shape is restored.
- **The ballistic ratio is about a quarter of the video ratio** (median
  0.26, range 0.07 to 0.58), and the two rank the specimens only loosely
  (Spearman ρ = 0.29, p = 0.14). With the video initial velocity in place of
  Δv: median 0.29, ρ = 0.35 (p = 0.07).
- **On the 40° designs the tip's final velocity is the carriage's** (figure
  18). Over the 5 to 25 ms window the tip and the carriage move up at the same
  speed to within 0.01 m/s on average. At the restored moment on the 80°
  designs the tip moves 0.43 to 1.08 m/s faster than the carriage.

### Ratio and m·(v_f/v_i)² against T180

![](figures/02_ratio_vs_T180.png)

- The grey open circles joined by dotted lines are the round 4 values of
  corny6 to corny9 (5 to 25 ms window).

![](figures/12_mass_times_ratio_squared_vs_T180.png)

- m is the specimen's mass from the issue #114 table
  ([`inputs/issue114_specimen_details.csv`](inputs/issue114_specimen_details.csv),
  column `mass_g`), and v_f/v_i is the speed ratio of figure 2. The mean and
  SD are over the 3 filmed drops of m·(v_f/v_i)² per drop. Values:
  [`results/mass_times_ratio_squared.csv`](results/mass_times_ratio_squared.csv).
- Every specimen hits at about the same speed, so m·(v_f/v_i)² is
  proportional to the kinetic energy the tip's mass leaves with:
  ½·m·v_f² = ½·v_i²·m·(v_f/v_i)².

![](figures/01_ratio_by_specimen.png)

### Accelerometer integration against the video

As before, v0 for the integration is the specimen's mean video initial
velocity, and the integrated vertical axis is CH4 of the top sensor. For the
80° designs the whole-record integral is averaged over the same window as the
video: the mean of the specimen's 3 round 5 windows, measured from the
integral's own impact time (the integrated drops are not the filmed drops).

![](figures/14_ratio_integral_vs_video.png)

- **As ratios** (integrated final vertical velocity ÷ video initial
  velocity, against the video final/initial ratio):
  - Whole record (panel a): every specimen is above the equality line, by
    +0.12 ± 0.03 on average; the integral is a median 2.08 times the video.
    Pearson r = 0.75.
  - Pulse only (panel b): +0.04 ± 0.12 on average, with the 80° designs
    well below the line (−0.02 to 0.06 against a video 0.14 to 0.29) and the
    40° designs above it. Pearson r = −0.66.

![](figures/03_final_velocity_integral_vs_video.png)

![](figures/07_final_velocity_pulse_only_vs_video.png)

- **The 80° designs in detail** (figure 17, bottom row, orange line: the
  median integral of drops 1 to 20). The integral rises with the video
  through the rebound, and both peak just before the restored moment
  (integral 1.8 to 2.0 m/s; video 1.4 to 2.2 m/s per drop). Then the video
  slows to about 0.4 m/s within about 5 ms, while the integral only falls to
  about 1.1 m/s and stays there. In the new window the integral is above the video by
  +0.40 (corny6), +0.42 (corny7), +0.73 (corny8) and +0.31 m/s (corny9).
- **Pulse only, details:** the integral stops where CH4, smoothed over
  0.5 ms, falls below 10 % of its peak: 2.0 to 2.5 ms after impact (middle
  half of the drops). The error against the stop time is in panel c of
  figure 7; no stop time brings the RMS error below 0.54 m/s.

![](figures/04_example_velocity_traces.png)

### Ballistic method against the video

The ballistic method is the campaign's `e_rebound` from issue #94:
e_rebound = g·t_second / (2·Δv). t_second is the time from impact to the
largest burst on the top sensor 15 to 70 ms later, read as the tip landing
back. Δv is the integral of the base sensor (CH5) over the impact pulse. The
values are the campaign's own, per specimen, drops 3 to 20
([`inputs/ballistic/`](inputs/ballistic/)).

![](figures/06_ratio_ballistic_vs_video.png)

- **Ratio (panel a):** the ballistic ratio is 0.014 to 0.063 against the
  video ratio's 0.088 to 0.299. Ballistic/video has a median of 0.26 (range
  0.07 to 0.58); Spearman ρ = 0.29 (p = 0.14).
- **Numerator (panel b):** g·t_second/2 is 0.08 to 0.34 m/s, below the video
  final velocity by 0.41 m/s on average (range 0.14 to 1.22 m/s). To match
  the video it would have to be a median 3.5 times larger.
- **Denominator (panel c):** the base Δv is the carriage's whole velocity
  change, arrival plus rebound, so it is larger than the video initial
  velocity (by 13.7 % on average). Δv and the video's whole change (initial +
  final) differ by +0.05 ± 0.24 m/s on average (1.1 %).

![](figures/11_ratio_ballistic_video_v0_vs_video.png)

- **With the video initial velocity in place of Δv (figure 11):** each
  ballistic ratio rises by the factor Δv/v0, 1.05 to 1.19 (mean 1.14). The
  ballistic/video median becomes 0.29 (range 0.08 to 0.66), and Spearman
  ρ = 0.35 (p = 0.07). Using one v0 for all specimens (4.62 m/s) changes each
  ballistic ratio by at most 5 %.
- Tables: [`results/ballistic_video_v0_table.md`](results/ballistic_video_v0_table.md),
  [`results/ballistic_and_pulse_only_table.md`](results/ballistic_and_pulse_only_table.md).

![](figures/08_tip_height_after_impact.png)

- **Where the tip goes after impact (figure 8):** the wired tip rises 13 to
  29 mm (median 18 mm) above where it was at impact, over the 40 to 60 ms
  after it. The ballistic model instead has the tip leave at impact and hop
  0.3 to 6 mm under gravity alone.
- **New in round 5: the carriage (dashed lines).** On the 40° designs the tip
  and the carriage rise together: the rise is the carriage coming back up off
  the compressed mat, with the specimen riding on it. On the 80° designs the
  tip first lags behind the carriage (compressed) and then overshoots it. The
  green bands are the round 5 windows.
- On corny7 and corny9 the jumps between about 5 and 30 ms are where the two
  housings overlap and come apart again, before the new window.
- Per-clip rise: [`results/tip_rise_after_impact_per_clip.csv`](results/tip_rise_after_impact_per_clip.csv).

### How much of the final velocity is the carriage

![](figures/18_tip_vs_carriage_final_velocity.png)

- The carriage's vertical velocity is computed from its track with the same
  formula as the tip's, over the same windows
  ([`results/carriage_velocity_per_clip.csv`](results/carriage_velocity_per_clip.csv)).
  In free fall it matches the tip's to within 0.14 m/s on every specimen.
- **40° designs:** tip − carriage is +0.01 m/s on average (range −0.07 to
  +0.19 m/s). Over 5 to 25 ms these specimens move with the carriage, so their
  final velocity, and so their video ratio, is mostly the carriage's rebound
  off the mat.
- **80° designs, round 5 window:** the carriage moves up at 0.21 to 0.28 m/s
  and the tip at 0.64 to 1.32 m/s, so the specimen's own spring-back adds 0.43
  to 1.08 m/s. Over the round 4 window the carriage was moving at about
  0.45 m/s on these four.

### How sensitive the corrected values are

The tip slows quickly right after the restored moment (figure 17), so the
corrected final velocities depend on the window
([`results/window_sensitivity.csv`](results/window_sensitivity.csv)). Mean
final vertical velocity of the 3 filmed drops (m/s):

| specimen | 3 ms window | 6 ms window (used) | 10 ms window | 6 ms, restored at +0.5 mm | 6 ms, restored at −0.5 mm |
|---|---|---|---|---|---|
| corny6 | 1.40 | 1.32 | 1.14 | 1.32 | 1.24 |
| corny7 | 0.90 | 1.00 | 0.99 | 1.14 | 0.84 |
| corny8 | 0.54 | 0.64 | 0.73 | 0.81 | 0.40 |
| corny9 | 0.95 | 1.13 | 1.00 | 1.21 | 0.92 |

- **Window width:** 3 or 10 ms instead of 6 ms lowers a clip's value by
  0.07 and 0.06 m/s on average, and changes it by up to 0.30 m/s.
- **Where the shape counts as restored:** calling it restored at +0.5 mm
  (slightly compressed) or −0.5 mm (slightly stretched) instead of 0 moves the
  moment by −0.7 or +1.1 ms on average, and the velocity by +0.10 or
  −0.17 m/s on average (up to 0.32 m/s).
- **corny8 is the least certain:** 0.40 to 0.81 m/s depending on these
  choices, because its velocity falls fastest at the restored moment.
- corny6, corny7 and corny9 stay at 0.84 m/s or more in every variant, above
  every 40° design (0.70 m/s at most). corny8 falls inside the 40° range for
  most of the choices.

### What I think of integrating the accelerometer now

The new window does not change the conclusion: integrating CH4 overestimates
the velocity after impact by about 0.5 m/s (0.28 to 0.93 m/s), when the answer
itself is 0.4 to 1.4 m/s.

- **Over the same window, the integral is still about twice the video**
  (+0.56 ± 0.16 m/s), on the 80° designs (+0.46 m/s) as on the 40° designs
  (+0.58 m/s).
- **The 80° designs show where the error comes from.** The integral follows
  the video through the rebound, up to the velocity peak just before the
  restored moment, then misses most of the sharp slow-down after it, and it
  does not come back afterwards. Elsewhere CH4 keeps an offset after the shock, so the integral
  keeps climbing while the tip slows.
- **What integration does well:** the velocity change through the impact,
  and the shape of the rebound up to the velocity peak.
- **A caution for interpreting the video ratio:** on the 40° designs the
  final velocity is the carriage's rebound off the mat (figure 18), so the
  video ratio of those specimens measures the drop carriage and mat as much as
  the specimen.

## Table

Mean ± SD over the 3 filmed drops (video) and over drops 1 to 20
(accelerometer). T180 is the mean ± SD over drops 3 to 20 from the issue #114
every-specimen tables (branch `claude/issue-114-20261013-1726`, commit
`4874229`, copied to [`inputs/issue114_specimen_details.csv`](inputs/issue114_specimen_details.csv)).
\* = 80° design, final window centred on the moment the shape is restored
(round 5); the others use 5 to 25 ms. Peak compression is the median clip's.
The integral and ballistic ratios use vertical velocities.

| specimen | peak compression (mm) | final window (ms after impact) | initial speed (m/s) | final speed (m/s) | final vertical (m/s, + up) | ratio final/initial | round 4 ratio | T180 | mass (g) | m·ratio² (g) | integral, final vertical (m/s) | integral ratio, whole record | integral ratio, pulse only | ballistic ratio (Δv) | ballistic ratio (video v_i) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| corny1 | 1.0 | 5.0 to 25.0 | 4.70 ± 0.02 | 0.528 ± 0.080 | 0.504 ± 0.096 | 0.112 ± 0.017 | 0.112 | 1.046 ± 0.003 | 20.20 | 0.258 ± 0.079 | 1.031 ± 0.037 | 0.219 ± 0.008 | 0.156 ± 0.018 | 0.029 ± 0.002 | 0.032 ± 0.002 |
| corny2 | 1.7 | 5.0 to 25.0 | 4.87 ± 0.01 | 0.515 ± 0.013 | 0.391 ± 0.021 | 0.106 ± 0.003 | 0.106 | 1.085 ± 0.003 | 20.21 | 0.227 ± 0.011 | 0.675 ± 0.041 | 0.139 ± 0.008 | 0.061 ± 0.005 | 0.030 ± 0.001 | 0.032 ± 0.001 |
| corny3 | 1.1 | 5.0 to 25.0 | 4.75 ± 0.01 | 0.462 ± 0.008 | 0.443 ± 0.014 | 0.097 ± 0.002 | 0.097 | 1.071 ± 0.001 | 20.15 | 0.190 ± 0.006 | 0.974 ± 0.036 | 0.205 ± 0.008 | 0.129 ± 0.004 | 0.029 ± 0.001 | 0.032 ± 0.001 |
| corny4 | 0.4 | 5.0 to 25.0 | 4.66 ± 0.03 | 0.542 ± 0.040 | 0.541 ± 0.041 | 0.117 ± 0.009 | 0.117 | 1.048 ± 0.003 | 20.56 | 0.280 ± 0.045 | 1.020 ± 0.037 | 0.219 ± 0.008 | 0.180 ± 0.006 | 0.014 ± 0.000 | 0.016 ± 0.000 |
| corny5 | 1.6 | 5.0 to 25.0 | 4.72 ± 0.01 | 0.564 ± 0.025 | 0.482 ± 0.009 | 0.119 ± 0.006 | 0.119 | 1.088 ± 0.010 | 20.58 | 0.294 ± 0.027 | 0.853 ± 0.081 | 0.181 ± 0.017 | 0.162 ± 0.029 | 0.028 ± 0.003 | 0.031 ± 0.003 |
| corny6 * | 6.3 | 30.4 to 36.4 | 4.53 ± 0.02 | 1.353 ± 0.048 | 1.322 ± 0.047 | 0.299 ± 0.012 | 0.140 | 0.911 ± 0.018 | 19.45 | 1.738 ± 0.134 | 1.720 ± 0.099 | 0.380 ± 0.022 | 0.060 ± 0.026 | 0.020 ± 0.008 | 0.023 ± 0.009 |
| corny7 * | 15.9 | 37.6 to 43.6 | 4.52 ± 0.01 | 1.053 ± 0.057 | 0.997 ± 0.036 | 0.233 ± 0.013 | 0.101 | 0.803 ± 0.003 | 19.62 | 1.068 ± 0.120 | 1.415 ± 0.097 | 0.313 ± 0.021 | -0.019 ± 0.009 | 0.032 ± 0.013 | 0.037 ± 0.015 |
| corny8 * | 7.7 | 37.3 to 43.3 | 4.52 ± 0.01 | 0.670 ± 0.110 | 0.636 ± 0.101 | 0.148 ± 0.025 | 0.126 | 0.954 ± 0.003 | 19.64 | 0.440 ± 0.139 | 1.362 ± 0.065 | 0.301 ± 0.014 | 0.045 ± 0.015 | 0.060 ± 0.017 | 0.069 ± 0.019 |
| corny9 * | 7.1 | 25.7 to 31.7 | 4.55 ± 0.01 | 1.297 ± 0.108 | 1.133 ± 0.112 | 0.285 ± 0.024 | 0.178 | 0.877 ± 0.004 | 19.46 | 1.591 ± 0.275 | 1.444 ± 0.051 | 0.318 ± 0.011 | -0.004 ± 0.004 | 0.062 ± 0.012 | 0.071 ± 0.014 |
| drran1 | 1.1 | 5.0 to 25.0 | 4.53 ± 0.02 | 0.586 ± 0.008 | 0.533 ± 0.006 | 0.129 ± 0.002 | 0.129 | 1.033 ± 0.002 | 19.31 | 0.323 ± 0.011 | 1.100 ± 0.074 | 0.243 ± 0.016 | 0.157 ± 0.011 | 0.063 ± 0.001 | 0.075 ± 0.000 |
| drran2 | 1.5 | 5.0 to 25.0 | 4.50 ± 0.01 | 0.467 ± 0.008 | 0.466 ± 0.008 | 0.104 ± 0.002 | 0.104 | 1.034 ± 0.001 | 19.33 | 0.208 ± 0.006 | 1.062 ± 0.025 | 0.236 ± 0.006 | 0.253 ± 0.002 | 0.041 ± 0.001 | 0.048 ± 0.001 |
| drran3 | 0.6 | 5.0 to 25.0 | 4.71 ± 0.01 | 0.488 ± 0.007 | 0.471 ± 0.012 | 0.104 ± 0.001 | 0.104 | 1.039 ± 0.001 | 19.92 | 0.213 ± 0.005 | 1.005 ± 0.027 | 0.213 ± 0.006 | 0.201 ± 0.004 | 0.014 ± 0.001 | 0.016 ± 0.001 |
| drran4 | 0.2 | 5.0 to 25.0 | 4.60 ± 0.01 | 0.563 ± 0.013 | 0.545 ± 0.019 | 0.122 ± 0.003 | 0.122 | 1.034 ± 0.002 | 19.92 | 0.298 ± 0.015 | 1.119 ± 0.019 | 0.243 ± 0.004 | 0.159 ± 0.003 | 0.031 ± 0.000 | 0.035 ± 0.000 |
| drran5 | -0.3 | 5.0 to 25.0 | 4.60 ± 0.01 | 0.497 ± 0.028 | 0.497 ± 0.028 | 0.108 ± 0.006 | 0.108 | 1.037 ± 0.002 | 19.88 | 0.234 ± 0.025 | 0.976 ± 0.023 | 0.212 ± 0.005 | 0.214 ± 0.004 | 0.017 ± 0.001 | 0.019 ± 0.001 |
| drran6 | -0.2 | 5.0 to 25.0 | 4.61 ± 0.01 | 0.510 ± 0.011 | 0.510 ± 0.011 | 0.111 ± 0.003 | 0.111 | 1.047 ± 0.004 | 19.24 | 0.236 ± 0.011 | 1.059 ± 0.040 | 0.230 ± 0.009 | 0.235 ± 0.003 | 0.017 ± 0.001 | 0.019 ± 0.001 |
| drran7 | 0.3 | 5.0 to 25.0 | 4.58 ± 0.05 | 0.553 ± 0.010 | 0.540 ± 0.018 | 0.121 ± 0.001 | 0.121 | 1.251 ± 0.010 | 20.06 | 0.293 ± 0.007 | 1.155 ± 0.037 | 0.253 ± 0.008 | 0.151 ± 0.008 | 0.027 ± 0.001 | 0.032 ± 0.001 |
| drran8 | 1.9 | 5.0 to 25.0 | 4.63 ± 0.01 | 0.701 ± 0.021 | 0.696 ± 0.019 | 0.151 ± 0.005 | 0.151 | 0.980 ± 0.005 | 19.32 | 0.443 ± 0.028 | 1.107 ± 0.081 | 0.239 ± 0.018 | 0.146 ± 0.007 | 0.039 ± 0.009 | 0.045 ± 0.010 |
| drran9 | -0.1 | 5.0 to 25.0 | 4.49 ± 0.01 | 0.529 ± 0.009 | 0.528 ± 0.009 | 0.118 ± 0.002 | 0.118 | 1.042 ± 0.001 | 19.34 | 0.268 ± 0.010 | 1.192 ± 0.026 | 0.265 ± 0.006 | 0.258 ± 0.002 | 0.018 ± 0.000 | 0.021 ± 0.000 |
| 2dran1 | 0.7 | 5.0 to 25.0 | 4.71 ± 0.00 | 0.517 ± 0.024 | 0.517 ± 0.024 | 0.110 ± 0.005 | 0.110 | 1.079 ± 0.004 | 19.48 | 0.235 ± 0.022 | 1.196 ± 0.024 | 0.254 ± 0.005 | 0.155 ± 0.010 | 0.025 ± 0.001 | 0.028 ± 0.001 |
| 2dran2 | -0.1 | 5.0 to 25.0 | 4.77 ± 0.01 | 0.419 ± 0.020 | 0.419 ± 0.020 | 0.088 ± 0.004 | 0.088 | 1.090 ± 0.006 | 19.65 | 0.152 ± 0.014 | 1.111 ± 0.029 | 0.233 ± 0.006 | 0.231 ± 0.003 | 0.015 ± 0.003 | 0.017 ± 0.003 |
| 2dran3 | 0.4 | 5.0 to 25.0 | 4.75 ± 0.04 | 0.494 ± 0.039 | 0.472 ± 0.036 | 0.104 ± 0.007 | 0.104 | 1.053 ± 0.004 | 20.15 | 0.218 ± 0.031 | 0.918 ± 0.053 | 0.193 ± 0.011 | 0.150 ± 0.041 | 0.031 ± 0.021 | 0.034 ± 0.023 |
| 2dran4 | 0.7 | 5.0 to 25.0 | 4.51 ± 0.01 | 0.568 ± 0.011 | 0.556 ± 0.021 | 0.126 ± 0.003 | 0.126 | 1.043 ± 0.003 | 20.19 | 0.320 ± 0.012 | 1.489 ± 0.050 | 0.330 ± 0.011 | 0.221 ± 0.014 | 0.037 ± 0.001 | 0.044 ± 0.001 |
| 2dran5 | -0.1 | 5.0 to 25.0 | 4.63 ± 0.02 | 0.433 ± 0.035 | 0.432 ± 0.035 | 0.093 ± 0.007 | 0.093 | 1.060 ± 0.001 | 20.22 | 0.177 ± 0.028 | 1.226 ± 0.043 | 0.265 ± 0.009 | 0.267 ± 0.004 | 0.017 ± 0.002 | 0.019 ± 0.003 |
| 2dran6 | -0.1 | 5.0 to 25.0 | 4.61 ± 0.04 | 0.496 ± 0.066 | 0.493 ± 0.064 | 0.107 ± 0.013 | 0.107 | 1.086 ± 0.020 | 19.54 | 0.227 ± 0.058 | 1.064 ± 0.059 | 0.231 ± 0.013 | 0.261 ± 0.013 | 0.026 ± 0.011 | 0.029 ± 0.012 |
| 2dran7 | 0.7 | 5.0 to 25.0 | 4.51 ± 0.02 | 0.500 ± 0.010 | 0.477 ± 0.010 | 0.111 ± 0.002 | 0.111 | 1.029 ± 0.002 | 20.32 | 0.250 ± 0.009 | 1.272 ± 0.027 | 0.282 ± 0.006 | 0.290 ± 0.005 | 0.038 ± 0.000 | 0.044 ± 0.001 |
| 2dran8 | 1.0 | 5.0 to 25.0 | 4.67 ± 0.00 | 0.643 ± 0.013 | 0.619 ± 0.013 | 0.138 ± 0.003 | 0.138 | 1.011 ± 0.001 | 19.51 | 0.370 ± 0.014 | 1.145 ± 0.027 | 0.245 ± 0.006 | 0.181 ± 0.004 | 0.034 ± 0.000 | 0.037 ± 0.000 |
| 2dran9 | 0.3 | 5.0 to 25.0 | 4.56 ± 0.01 | 0.427 ± 0.006 | 0.403 ± 0.002 | 0.094 ± 0.002 | 0.094 | 1.045 ± 0.002 | 19.65 | 0.173 ± 0.005 | 1.153 ± 0.029 | 0.253 ± 0.006 | 0.261 ± 0.003 | 0.051 ± 0.001 | 0.059 ± 0.001 |

- [`results/round5_table.md`](results/round5_table.md): this table.
- [`results/specimen_summary.csv`](results/specimen_summary.csv): per specimen,
  including vertical and sideways components, the final window and the
  within-window SD.
- [`results/video_per_clip.csv`](results/video_per_clip.csv): per filmed drop.
- [`results/accel_integration_per_drop.csv`](results/accel_integration_per_drop.csv)
  and [`results/accel_pulse_only_per_drop.csv`](results/accel_pulse_only_per_drop.csv):
  per accelerometer drop.
- [`results/ratio_integral_vs_video.csv`](results/ratio_integral_vs_video.csv):
  the ratios of figure 14.
- [`results/specimen_table.md`](results/specimen_table.md): the velocity
  table in the round 4 layout (speeds, vertical, integral, 3-axis integral).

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
  frames are in [`annotation/untracked_*.jpg`](annotation/).

## How the tip is picked and tracked

- **Clips.** Sony RX100 IV high-frame-rate clips at 959.04 frames/s (one frame
  every 1.043 ms), stored as 59.94 frame/s MP4s on the lab's Box share
  ([`box-ids/video/`](box-ids/video/)). The camera is turned a quarter turn,
  so "down" points to the right of the frame and the top of the specimen to
  the left.
- **Which tip** ([`pick_wired_tip.py`](pick_wired_tip.py)). The tip the small
  white accelerometer cable enters, confirmed by eye on the last frame of one
  clip per specimen (specimen at rest on the carriage). To put the point at
  the same spot on that housing in every specimen, the 64 × 64 px patch around
  the round 1 to 3 point (the left end of the upper tip's housing) is matched
  against the region below it, and the lowest good match in the left-hand
  column of tips is taken. Result:
  [`annotations.json`](annotations.json), key `tip`; the round 1 to 3 point is
  kept as `tip_upper_rounds1_3`.
- **Other clips of the same specimen** are matched to the reference clip by
  cross-correlating the specimen region of their last frames (correlation 0.98
  to 0.99, shifts of a few pixels). The region is the same as in rounds 1 to
  3, so the shifts are unchanged.
- **Backward pass** ([`track_tip.py`](track_tip.py), function `track`). The
  key frames (every ~30th frame) locate the impact to within 30 frames. About
  260 full-size frames around it are read, and the tip is followed backward in
  time from the end of that window with normalized cross-correlation template
  matching and a sub-pixel peak fit. The template is the 64 × 64 px patch
  around the tip in the rest frame; when that matches poorly, a patch cut from
  the previous tracked frame is used instead (motion blur, or a tip that has
  twisted).
- **Forward pass (new in round 4;** `track_forward` in
  [`track_tip.py`](track_tip.py), `stitch` in [`run_tracking.py`](run_tracking.py)).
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
- **Tracks:** [`results/tracks/`](results/tracks/). Each track CSV has the
  joined track (`x_px`, `y_px`, `ncc`, `source`) and both passes (`x_bwd`,
  `y_bwd`, `x_fwd`, `y_fwd`).

## How the carriage is tracked and the compression measured

[`track_carriage.py`](track_carriage.py) and [`rebound_window.py`](rebound_window.py).

- **Carriage track.** A patch of the carriage in the clip's last frame is
  followed through the same frames as the tip, backward in time from the end,
  with the same NCC template matching and sub-pixel peak fit. Four patches are
  tried and the one with the highest median NCC from 5 ms before to 60 ms
  after impact is kept (0.90 to 0.98):
  - just past the bottom joints, level with the top tips (the carriage
    plate, its edge and the label behind it; used on 61 clips);
  - the same patch cut down to stay inside the frame (18 clips of drran1 to
    drran7, where the carriage sits at the right edge of the frame);
  - patches on the plate below and above the specimen in the image (the one
    above is used on 2 clips of drran2).
  A patch must end at least 100 px from the right edge of the frame at rest,
  because the carriage moves up to about 80 px further right (down) during
  the impact, and a patch that leaves the frame sticks at the edge.
- **Perspective.** The carriage face is nearer the camera than the tip, so the
  same movement is more pixels on the carriage: k = 1.02 to 1.17 times more,
  fitted per clip over free fall (25 to 4 ms before impact), where the
  specimen cannot deform: x_carr − x_carr,rest = k·(x_tip − x_tip,rest) + b.
- **Compression at the wired tip:**
  c = [(x_tip − x_tip,rest) − (x_carr − x_carr,rest)/k] × (mm per px).
  The camera is turned, so +x is down. c > 0: the tip is closer to the
  carriage than at rest (compressed); c < 0: stretched. The rest positions are
  from the clip's last frame, where the perceived height was also measured.
- **Significant deformation:** the peak of c (3-frame mean, within 45 ms of
  impact) on the specimen's median clip is above 3 mm.
- **Restored moment:** the last time within 45 ms of impact that c is above
  1.5 mm marks the end of the compressed phase; the restored moment is the
  first time after it that c is back to 0, interpolated between frames. The
  1.5 mm level keeps the dips of the tracked point during the housing overlap
  on the 80° designs (figure 17, top row, about 20 to 28 ms) from being taken
  for the restored moment.
- **Outputs:** [`results/shape_per_clip.csv`](results/shape_per_clip.csv),
  [`results/shape_per_specimen.csv`](results/shape_per_specimen.csv),
  [`results/final_windows.csv`](results/final_windows.csv) (the final window of
  every clip, read by `velocity_analysis.py`) and
  [`results/compression_traces.csv`](results/compression_traces.csv).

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
  `bo/per-specimen-stls/`; [`inputs/design_heights_from_stl.json`](inputs/design_heights_from_stl.json)).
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
  120 px of the tip's rest position are searched.
- **Initial velocity:** mean over t50 − 25 ms to t50 − 5 ms (19 to 20 frames).
  Frames more than 25 % away from the window median are dropped first.
- **Final velocity:**
  - 40° designs: mean over t50 + 5 ms to t50 + 25 ms, as in rounds 1 to 4.
  - 80° designs (round 5): mean over the restored moment ± 3 ms.
  - In both, single-frame spikes more than 1 m/s from their neighbours are
    dropped first (`n_post_glitches` in
    [`results/video_per_clip.csv`](results/video_per_clip.csv)).
- **The 5 ms gaps** keep the sharp change itself out of both averages: the
  tip's velocity goes from −4.6 to about 0 m/s within about 3 ms of t50.
- **Ratio:** final speed / initial speed, from the window-averaged velocities.
  The vertical-only version, −(final vertical) / (initial vertical), is also in
  the tables (`ratio_z`); figures 6, 11 and 14 use it, because the ballistic
  method and CH4 only see vertical motion.

## How the accelerometer is integrated

[`velocity_analysis.py`](velocity_analysis.py), function `accel_drop`;
pulse only in [`ballistic_and_short_window.py`](ballistic_and_short_window.py).

- **Data.** Every drop (1 to 20) of each tracked specimen: the 50 kHz
  waveforms rebuilt from the TP4 captures on Box
  ([`fetch_waveforms.py`](fetch_waveforms.py), the issue #114 recipe). The
  three axes of the top sensor are CH2, CH3 and CH4, with CH4 along the drop.
- **Integration.** v(t) = v0 + ∫ a dt, trapezoidal, from the first sample of
  the record. g is taken off the vertical axis, since an accelerometer reads
  0 g in free fall.
- **Initial value.** v0 points straight down. Its size is the specimen's mean
  video initial velocity, carried forward in free fall from the middle of the
  video's initial window to the first sample of the record. The record starts
  about 2.5 ms before t50, when the pulse has already begun.
- **Whole record.** t50 is found on the integrated vertical velocity exactly
  as on the video. The final velocity is the mean over the specimen's final
  window measured from that t50: 5 to 25 ms, or for the 80° designs the mean
  of their clips' round 5 windows (25.7 to 31.7 ms for corny9 up to 37.6 to
  43.6 ms for corny7).
- **Pulse only.** Vertical axis only, from the first sample to where CH4,
  smoothed over 0.5 ms, falls below 10 % of its peak; the velocity there is
  taken as the final velocity.
- **Comparison.** Per specimen: the mean of the 20 integrated drops against
  the mean of the 3 filmed drops. The drran and 2dran clips were filmed at
  random drops, so a drop-by-drop pairing is not available for every clip.

## Caveats

- **The corrected final velocities depend on the window** by up to about
  0.3 m/s (see the sensitivity table), because the tip slows quickly right
  after the restored moment.
- **The compression is measured at the wired tip only**, along the drop. On
  the 80° designs the top also tilts as it folds, and during the housing
  overlap (about 9 to 29 ms) the tracked point is on the two overlapping
  housings, so the compression there is not the wired tip's. The restored
  moment always comes after the overlap.
- **Rest shape as the original shape.** The rest shape carries the
  specimen's own weight. In free fall, with no load, the 80° designs are
  0.4 to 0.8 mm longer than at rest (`c_freefall_mm` in
  [`results/shape_per_clip.csv`](results/shape_per_clip.csv)); taking that as
  the original shape would put the restored moment slightly later (compare
  the −0.5 mm column of the sensitivity table).
- **Scale.**
  - The perceived height is hand-marked (±2 to 3 %), and the true height is
    the design value from the STL, not a caliper measurement.
  - Lens distortion and depth are not corrected: the two tips' initial speeds
    differ by up to 3 % on the same specimen (round 4, figure 13b), and the
    carriage needs its own scale factor k.
  - The ratio does not depend on any of this. The integrated final velocity
    does, by about 0.05 m/s per 1 % of scale error.
- **The tracked point is the outside of the housing, not the sensor.** On the
  soft 80° designs the top tilts as it folds, so the housing's edge and the
  sensor inside it move a little differently.
- **Video and accelerometer comparisons are per specimen, not per drop.** The
  integrated drops (1 to 20) are not the same drops as the 3 filmed ones.

## Reproduce

```bash
pip install numpy scipy pandas matplotlib opencv-python-headless imageio-ffmpeg
python fetch_waveforms.py --raw /tmp/drop-raw --batches corny drran 2dran   # accelerometer CSVs -> _cache/
# clips: download the MP4s listed in box-ids/video/*.json into /tmp/vid/<batch>/
# (the drran files are named "drranN - K.MP4" on Box; rename them to drranN-K.MP4)
python pick_wired_tip.py --videos /tmp/vid        # round 4: tip the white cable enters -> annotations.json
python run_tracking.py --videos /tmp/vid          # tip tracks (both passes, joined) -> results/tracks/
python track_carriage.py --videos /tmp/vid        # round 5: carriage tracks -> results/tracks/*_carriage.*
python velocity_analysis.py                       # first pass, 5 to 25 ms for every clip (t50 for the next step)
python rebound_window.py                          # round 5: compression, restored moment, final windows
python velocity_analysis.py                       # tables with the round 5 windows -> results/
python make_figures.py                            # figures 1 to 4
python ballistic_and_short_window.py              # figures 6 to 8, ballistic and pulse-only tables
python ballistic_video_vinit.py                   # figure 11
python round4_figures.py                          # figures 12 to 15
python round5_figures.py                          # figures 16 to 18, sensitivity, carriage, round5_table.md
python restored_window_video.py --videos /tmp/vid # check video and stills (figure 19)
python qa_montage.py --videos /tmp/vid            # check sheets (figure 5)
python tracking_check_video.py --videos /tmp/vid  # round 4 check video and inset grid (figure 9)
python perceived_height_frames.py --videos /tmp/vid  # height frames (figure 10)
```

`rebound_window.py` needs a `results/video_per_clip.csv` for the impact times,
so on a fresh run delete `results/final_windows.csv` before the first
`velocity_analysis.py`. Figures 5, 9, 10, 13 and 15 are unchanged from round 4
(they show the tracking, which round 5 did not change).
