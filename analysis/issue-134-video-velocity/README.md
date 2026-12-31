# Issue #134: velocity of the accelerometer tip from the drop videos

Justin asked on [issue #134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134)
for the velocity of the top tip that houses the accelerometer, measured from
the slow-motion drop videos. The video velocities are then used to check the
accelerometer integration and the ballistic method of issue #94. There have
been eight requests:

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
- **Round 5 (2026-12-07):** for the specimens that deform significantly (the
  four 80° designs), the final velocity was taken at the moment the specimen
  is back to its original shape.
- **Round 6 (2026-12-15):** the final velocity is the largest upward velocity
  after impact, for every specimen, and the carriage's final velocity is its
  own largest upward velocity. The ballistic, accelerometer and carriage
  comparisons are redone with it.
- **Round 7 (2026-12-28, Marcus):** the velocity of the specimen's centre of
  mass and of the tip relative to the carriage, from the same tracks, and
  whether the integrated accelerometer can serve the optimizer. Written up in
  [`README_round7_center_of_mass.md`](README_round7_center_of_mass.md)
  (figures 26 to 28). It adds to round 6 and changes none of its numbers.
- **Round 8 (2026-12-31, Marcus):** e from the integrated accelerometer, read
  Justin's way (round 6 reading c), for every drop-tested specimen, and the
  campaign's T180 vs I_reb front redrawn with it. Written up in
  [`README_round8_integral_e_all_specimens.md`](README_round8_integral_e_all_specimens.md)
  (figures 29 to 32). It adds to round 6 and changes none of its numbers.

**Everything in this README is round 6.** The round 5 write-up is kept in
[`README_round5_restored_window.md`](README_round5_restored_window.md), and
its figures (2, 3, 6 to 8, 11, 12, 14 and 16 to 19) are unchanged. Round 4:
[`README_round4_window_5_25ms.md`](README_round4_window_5_25ms.md); rounds 1
to 3: [`README_rounds1-3_upper_tip.md`](README_rounds1-3_upper_tip.md). The
round 6 numbers are all in [`results/round6_stats.json`](results/round6_stats.json).

## Round 6: the final velocity is the peak upward velocity

### The new final velocity

- **Why.** In Justin's model the block leaves the structure after the
  collision and travels upward ballistically, so the structure does no
  negative work on it. On the real specimen the closest equivalent is the
  moment the tip's upward velocity peaks: up to then the structure pushes the
  tip up, and after it the structure slows the tip down.
- **Definition, per filmed drop.** The largest upward vertical velocity of
  the wired tip from the impact (t50) to 50 ms after it. Each velocity is the
  tip's displacement over 3 consecutive frames divided by 3 frame intervals
  (3.1 ms), in Justin's formula. Single-frame tracking glitches after impact
  are removed first, as in every round.
- **Why 3 frames.** One frame-to-frame velocity scatters by about 0.1 m/s, so
  its largest value would be pushed up by the noise. Over 3 frames the scatter
  in free fall is 0.03 m/s (median clip; at most 0.05 m/s). The peaks of the
  80° designs are only about 5 ms wide, so a longer window would cut them
  down. The effect of this choice is in
  [How sensitive the peak is to the averaging](#how-sensitive-the-peak-is-to-the-averaging).
- **Carriage.** The same, from the carriage track of round 5, with its pixels
  divided by k for perspective.
- **For every specimen.** I found no reason not to: the peak is clear in all
  81 clips (figure 20). One point to keep in mind for the 40° designs: their
  tip peaks together with the carriage, 1.6 to 8.8 ms after impact, and only
  0.13 m/s faster on average (figure 25). For those specimens the peak mostly
  measures the carriage coming back up off the mat, not the specimen's own
  spring-back.
- **The ratio is vertical:** peak upward velocity / initial downward
  velocity, both vertical, because the peak is defined on the vertical
  velocity.
- **The circles** in figures 21 to 25 mark the four 80° designs (corny6 to
  corny9), the specimens that deform significantly (round 5, figure 16).

![](figures/20_peak_velocity_traces.png)

- Figure 20 shows every filmed drop: the 3-frame velocity of the tip (blue)
  and of the carriage (dashed), the picked peaks (red dots and black
  squares), and the median accelerometer integral (orange; see
  [Accelerometer integration](#accelerometer-integration-against-the-video)).
- On the 80° designs every peak comes at least 4.7 ms after the two top
  housings separate (grey ticks), so no peak is taken while the tracked point
  is on the overlapping housings.

### Why the peak comes before the shape is restored

- On the 80° designs the peak comes 0.5 to 5.7 ms (mean 3.1 ms) before the
  restored moment of round 5, while the specimen is still slightly
  compressed.
- This is most likely damping. The tip speeds up as long as the
  structure pushes it up harder than its weight. At the rest shape the
  elastic push equals the weight. While the specimen re-extends, though,
  damping in the structure resists the extension and takes up part of the
  push, so the push falls to the weight, and the tip stops speeding up,
  before the rest shape is reached. Without damping the peak would come
  exactly at the rest shape.
- In Justin's model the block would separate at about this moment. The real
  tip is held by the structure, so after the peak it is slowed down instead
  of flying free (figure 24).

### Results in short

- **Peak upward velocity of the tip:** 0.68 to 1.28 m/s on the 23 40°
  designs, 1.6 to 8.8 ms after impact; 1.41 to 1.75 m/s on the four 80°
  designs, 26 to 38 ms after impact. That is a median 1.7 times the round 5
  final velocity on the 40° designs and 1.6 times on the 80° designs.
- **Ratio peak / initial:** 0.14 to 0.28 on the 40° designs and 0.31 to 0.39
  on the 80° designs. The repeat drops agree: the largest SD of the ratio
  within a specimen is 0.025.
- **Ratio against T180:** Spearman ρ = −0.65 (p = 0.0002), Pearson r = −0.76
  (p = 4 × 10⁻⁶), as strong as in round 5 (ρ = −0.65). 40° designs alone:
  ρ = −0.44 (p = 0.035).
- **Accelerometer:** the first peak of the integral after impact comes at the
  same moment as the video peak (0.8 ± 1.0 ms later) and follows it closely
  (Pearson r = 0.88), but reads high: +0.22 m/s (15 %) on the 80° designs and
  +0.36 m/s (43 %) on the 40° designs. The largest value of the integral over
  the whole 50 ms is set by drift on every 40° design (r = 0.30), and the
  pulse-only value misses the 80° peaks (r = −0.77).
- **Ballistic:** g·t_second/2 is a median one sixth of the video peak. The
  ballistic ratio is a median 0.16 of the video ratio with the video initial
  velocity as its denominator (0.14 with Δv), and the two rank the specimens
  alike only loosely (Spearman ρ = 0.42, p = 0.03).
- **Tip against carriage:** on the 40° designs the tip's peak is the
  carriage's plus 0.13 m/s on average. On the 80° designs the tip peaks 0.77
  to 1.09 m/s above the carriage's peak, 22 to 32 ms after it.

### Ratio and m·(v_peak/v_i)² against T180

![](figures/21_peak_ratio_vs_T180.png)

- **m·(v_peak/v_i)²:** Spearman ρ = −0.63 (p = 0.0005), Pearson r = −0.79.
  40° designs alone: ρ = −0.40 (p = 0.06). m is the specimen's mass from the
  issue #114 table, and the mean and SD are over the 3 filmed drops of
  m·(v_peak/v_i)² per drop.
- As in round 5, the 80° designs carry most of the trend: they have the
  lowest T180 and the highest ratios.

### Accelerometer integration against the video

As in rounds 1 to 5, CH4 (the top sensor's vertical axis) is integrated from
the specimen's mean video initial velocity, for drops 1 to 20, and it is
averaged over 3.1 ms like the video. Three ways of reading a peak off the
integral, one per column of figure 22:

- **a. Whole record:** the largest value from 0 to 50 ms after impact, the
  same search as the video.
- **b. Pulse only:** the value where the pulse ends (CH4, smoothed over
  0.5 ms, below 10 % of its peak; 2.0 to 2.5 ms after impact for the middle
  half of the drops), as in rounds 2 to 5.
- **c. First peak:** the first local maximum after impact that stands at
  least 0.02 m/s above the dips on either side. This needs the accelerometer
  alone. As a check, the largest value within 3 ms of the video's peak time
  gives the same numbers to within 0.02 m/s.

![](figures/22_peak_integral_vs_video.png)

| | a. whole record, 0 to 50 ms | b. pulse only | c. first peak |
|---|---|---|---|
| Pearson r with the video, all 27 | 0.30 (p = 0.13) | −0.77 (p = 2 × 10⁻⁶) | 0.88 (p = 1 × 10⁻⁹) |
| Pearson r, 40° designs only | 0.22 (p = 0.30) | −0.27 (p = 0.22) | 0.73 (p = 7 × 10⁻⁵) |
| Pearson r of the ratios, all 27 | 0.37 | −0.74 | 0.89 |
| integral − video, mean ± SD (m/s) | +0.77 ± 0.30 | −0.18 ± 0.65 | +0.34 ± 0.14 |
| 80° designs, mean (m/s) | +0.22 (+15 %) | −1.51 (−94 %) | +0.22 (+15 %) |
| 40° designs, mean ± SD (m/s) | +0.86 ± 0.20 (+106 %) | +0.05 ± 0.33 (+9 %) | +0.36 ± 0.13 (+43 %) |
| RMS error (m/s) | 0.82 | 0.66 | 0.37 |

- **a. Whole record.** On the 80° designs the integral has a real peak, at
  the same moment as the video: corny6 1.92 against 1.61 m/s, corny7 1.77
  against 1.75, corny8 1.85 against 1.41, corny9 1.78 against 1.64. On every
  40° design the largest value comes at 46 to 50 ms, the end of the search:
  CH4 keeps an offset after the shock, so the integral keeps climbing, and the
  number depends on where the search stops (to 30 ms instead: +0.47 m/s on
  the 40° designs).
- **b. Pulse only.** On the 40° designs it is close on average (+0.05 m/s),
  because their peak comes just after the pulse, but it scatters (SD
  0.33 m/s) and does not follow the video (r = −0.27). On the 80° designs it
  stops 24 to 35 ms before the peak.
- **c. First peak.** This works for both groups. The integral's first peak
  comes 0.8 ± 1.0 ms after the video's (−1.1 to +3.1 ms per specimen), and
  the error is mostly an offset: its scatter about the mean offset is
  0.14 m/s.

### Ballistic method against the video

The ballistic method is the campaign's `e_rebound` from issue #94:
e_rebound = g·t_second / (2·Δv), with t_second the time from impact to the
largest burst on the top sensor 15 to 70 ms later, and Δv the integral of the
base sensor (CH5) over the impact pulse. The values are the campaign's own,
per specimen, drops 3 to 20 ([`inputs/ballistic/`](inputs/ballistic/)).

![](figures/23_peak_ratio_ballistic_vs_video.png)

- **Ratio (panel a).** With the video initial velocity as the denominator
  (filled), the ballistic ratio is a median 0.16 of the video ratio (range
  0.06 to 0.38); Pearson r = 0.40 (p = 0.04), Spearman ρ = 0.42 (p = 0.03).
  With Δv (open, the campaign's e_rebound): median 0.14 (0.06 to 0.32),
  r = 0.40, ρ = 0.37 (p = 0.055).
- **Numerator (panel b).** g·t_second/2 is 0.08 to 0.34 m/s; the video peak
  is 0.68 to 1.75 m/s, a median 6.2 times larger (0.80 m/s larger on
  average). Pearson r = 0.38 (p = 0.05).
- **Denominator (panel c).** Δv is the carriage's whole change of velocity
  through the impact. With the carriage's own peak now measured, it can be
  compared with the video directly: Δv − (carriage initial + carriage peak) =
  −0.09 ± 0.18 m/s (−1.6 %). Δv differs little between specimens (5.1 to
  5.4 m/s), about as much as this scatter, so the two do not line up
  specimen by specimen (r = −0.08). Δv is larger than the tip's initial
  velocity by 0.63 m/s on average, which is why the ballistic ratio rises
  when the video initial velocity replaces it.

![](figures/24_tip_height_peak_vs_ballistic.png)

- **Figure 24:** the height of the wired tip (blue) and of the carriage
  (dashed) from the video; the path the tip would take in free flight from
  its peak (purple dots: Justin's model, starting at the peak velocity); and
  the hop the ballistic method assumes (orange).
- **After its peak the tip rises a further 13 to 27 mm on the 40° designs
  and 8 to 12 mm on the 80° designs.** Free flight from the peak would take it
  23 to 87 mm and 93 to 162 mm higher. So right after the peak the tip is
  slowed down much harder than gravity alone would: by the structure, and on
  the 40° designs by the carriage it rides on.
- **The ballistic method** has the tip leave at impact at 0.08 to 0.34 m/s.
  Neither its start time nor its speed matches the video.

### Tip against carriage

![](figures/25_tip_vs_carriage_peak_velocity.png)

- **Each body's own peak,** as Justin asked, so the comparison does not
  depend on a shared window.
- **40° designs.** The carriage peaks at 0.65 to 0.88 m/s, 1.2 to 7.7 ms after
  impact, and the tip at about the same time, 0.13 m/s faster on average
  (−0.17 to +0.52 m/s). The largest differences are drran8 (+0.52 m/s),
  2dran8 (+0.43), drran7 (+0.36) and 2dran7 (+0.32), where the tip briefly
  moves up relative to the carriage (the bump at about 8 ms in figure 20).
- **80° designs.** The carriage peaks at 0.62 to 0.67 m/s soon after impact,
  like on the 40° designs. The tip peaks 0.77 to 1.09 m/s higher, 26 to 38 ms
  after impact. That difference is the specimen's own spring-back.
- **drran2:** its carriage velocity swings by about ±0.4 m/s (figure 20),
  which no other specimen shows. Two of its three clips use the carriage patch
  above the specimen, so I take the swings to be tracking error, and its
  carriage peak (0.88 m/s) is the least certain.

### How sensitive the peak is to the averaging

Mean over specimens; the integral is averaged over the same time as the video
in each row ([`results/round6_sensitivity_n_frames.csv`](results/round6_sensitivity_n_frames.csv)).

| frames averaged | tip peak, 40° designs (m/s) | tip peak, 80° designs (m/s) | carriage peak (m/s) | ratio against T180, Spearman ρ | integral first peak − video (m/s) | Pearson r, integral first peak against video |
|---|---|---|---|---|---|---|
| 1 (1.0 ms) | 0.93 | 1.82 | 0.79 | −0.59 | +0.26 | 0.70 |
| 3 (3.1 ms, used) | 0.85 | 1.60 | 0.71 | −0.65 | +0.34 | 0.88 |
| 5 (5.2 ms) | 0.81 | 1.48 | 0.68 | −0.66 | +0.36 | 0.88 |
| 7 (7.3 ms) | 0.76 | 1.40 | 0.65 | −0.66 | +0.38 | 0.87 |
| 10 (10.4 ms) | 0.71 | 1.23 | 0.62 | −0.67 | +0.41 | 0.86 |

- Between 1 and 10 frames the mean peak falls from 0.93 to 0.71 m/s on the
  40° designs and from 1.82 to 1.23 m/s on the 80° designs, whose peaks are
  narrow. None of the conclusions change.
- With 10 frames the first-peak rule finds no peak on drran9 (its early peak
  is smoothed away), so that row has 26 specimens for the integral.

### What I think of integrating the accelerometer now

- **Read at its first peak, the integral now does better than in any earlier
  round.** It peaks at the same moment as the video and ranks the specimens
  the same way (r = 0.88 for all 27, 0.73 within the 40° designs).
- **It still reads too high,** by about a sixth on the 80° designs
  (+0.22 m/s) and by about two fifths on the 40° designs (+0.36 m/s). The
  error is mostly an offset: about its mean, it scatters by 0.14 m/s.
- **So the first peak of the integral is usable for ranking specimens by
  rebound, but not as an absolute velocity** unless that offset is
  calibrated against filmed drops.
- **The other two readings should not be used for the rebound:** the
  whole-record maximum is set by the drift after the shock on every 40°
  design, and the pulse-only value ends 24 to 35 ms before the 80° designs
  reach their peak.
- **A caution for the 40° designs:** their peak is mostly the carriage's
  rebound off the mat (figure 25), so their ratios say more about the drop
  carriage and the mat than about the specimen.

## Table

Mean ± SD over the 3 filmed drops (video) and over drops 1 to 20
(accelerometer). T180 is the mean ± SD over drops 3 to 20 from the issue #114
every-specimen tables (branch `claude/issue-114-20261013-1726`, commit
`4874229`, copied to [`inputs/issue114_specimen_details.csv`](inputs/issue114_specimen_details.csv)).
\* = 80° design, deforms significantly. All velocities are vertical. "round 5
ratio" is the vertical ratio of round 5. The ballistic columns are the
campaign's own values (drops 3 to 20).

| specimen | initial velocity, down (m/s) | peak upward velocity (m/s) | peak time (ms) | ratio peak/initial | round 5 ratio | T180 | m·ratio² (g) | carriage peak (m/s) | carriage peak time (ms) | integral, largest 0 to 50 ms (m/s) | integral, pulse only (m/s) | integral, first peak (m/s) | ballistic ratio (Δv) | ballistic ratio (video v_i) | g t_second / 2 (m/s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| corny1 | 4.70 ± 0.02 | 0.835 ± 0.062 | 5.1 ± 0.3 | 0.178 ± 0.013 | 0.107 | 1.046 ± 0.003 | 0.639 ± 0.092 | 0.757 ± 0.067 | 4.4 ± 1.3 | 1.644 ± 0.064 | 0.732 ± 0.083 | 1.206 ± 0.031 | 0.029 ± 0.002 | 0.032 ± 0.002 | 0.151 ± 0.008 |
| corny2 | 4.86 ± 0.01 | 0.773 ± 0.029 | 3.7 ± 0.2 | 0.159 ± 0.005 | 0.080 | 1.085 ± 0.003 | 0.511 ± 0.035 | 0.749 ± 0.038 | 2.3 ± 1.0 | 1.371 ± 0.103 | 0.299 ± 0.026 | 0.906 ± 0.026 | 0.031 ± 0.001 | 0.032 ± 0.001 | 0.156 ± 0.002 |
| corny3 | 4.75 ± 0.01 | 0.677 ± 0.002 | 5.7 ± 0.8 | 0.143 ± 0.000 | 0.093 | 1.071 ± 0.001 | 0.409 ± 0.002 | 0.709 ± 0.018 | 4.6 ± 0.4 | 1.611 ± 0.066 | 0.613 ± 0.019 | 1.029 ± 0.036 | 0.029 ± 0.000 | 0.032 ± 0.001 | 0.151 ± 0.003 |
| corny4 | 4.66 ± 0.03 | 0.798 ± 0.049 | 6.7 ± 1.1 | 0.171 ± 0.011 | 0.116 | 1.048 ± 0.003 | 0.605 ± 0.080 | 0.706 ± 0.036 | 5.3 ± 1.0 | 1.555 ± 0.115 | 0.838 ± 0.029 | 1.057 ± 0.023 | 0.014 ± 0.000 | 0.016 ± 0.000 | 0.075 ± 0.001 |
| corny5 | 4.72 ± 0.01 | 0.835 ± 0.121 | 5.6 ± 1.4 | 0.177 ± 0.025 | 0.102 | 1.088 ± 0.010 | 0.652 ± 0.185 | 0.734 ± 0.016 | 4.2 ± 0.8 | 1.512 ± 0.100 | 0.763 ± 0.136 | 1.004 ± 0.167 | 0.028 ± 0.003 | 0.031 ± 0.003 | 0.146 ± 0.014 |
| corny6 * | 4.53 ± 0.02 | 1.610 ± 0.068 | 32.1 ± 1.6 | 0.356 ± 0.016 | 0.292 | 0.911 ± 0.018 | 2.462 ± 0.221 | 0.673 ± 0.016 | 5.7 ± 0.3 | 1.917 ± 0.048 | 0.273 ± 0.116 | 1.917 ± 0.048 | 0.020 ± 0.008 | 0.023 ± 0.009 | 0.102 ± 0.043 |
| corny7 * | 4.52 ± 0.01 | 1.748 ± 0.053 | 37.5 ± 0.7 | 0.387 ± 0.011 | 0.221 | 0.803 ± 0.003 | 2.940 ± 0.167 | 0.657 ± 0.015 | 5.1 ± 0.7 | 1.766 ± 0.064 | -0.086 ± 0.039 | 1.766 ± 0.064 | 0.032 ± 0.013 | 0.037 ± 0.015 | 0.167 ± 0.066 |
| corny8 * | 4.52 ± 0.01 | 1.410 ± 0.076 | 35.0 ± 0.4 | 0.312 ± 0.017 | 0.141 | 0.954 ± 0.003 | 1.917 ± 0.207 | 0.639 ± 0.008 | 5.5 ± 1.0 | 1.847 ± 0.056 | 0.203 ± 0.067 | 1.847 ± 0.056 | 0.060 ± 0.017 | 0.069 ± 0.019 | 0.313 ± 0.087 |
| corny9 * | 4.55 ± 0.01 | 1.645 ± 0.102 | 26.3 ± 0.2 | 0.362 ± 0.023 | 0.249 | 0.877 ± 0.004 | 2.553 ± 0.332 | 0.621 ± 0.019 | 4.7 ± 1.5 | 1.776 ± 0.046 | -0.016 ± 0.019 | 1.776 ± 0.046 | 0.062 ± 0.012 | 0.072 ± 0.014 | 0.325 ± 0.063 |
| drran1 | 4.53 ± 0.02 | 0.903 ± 0.021 | 8.1 ± 0.6 | 0.199 ± 0.005 | 0.118 | 1.033 ± 0.002 | 0.767 ± 0.040 | 0.700 ± 0.011 | 5.3 ± 0.5 | 1.725 ± 0.091 | 0.711 ± 0.050 | 1.309 ± 0.080 | 0.063 ± 0.001 | 0.075 ± 0.000 | 0.339 ± 0.001 |
| drran2 | 4.50 ± 0.01 | 0.711 ± 0.020 | 2.3 ± 0.9 | 0.158 ± 0.005 | 0.104 | 1.034 ± 0.001 | 0.482 ± 0.029 | 0.877 ± 0.138 | 2.9 ± 1.8 | 1.713 ± 0.065 | 1.140 ± 0.009 | 1.136 ± 0.011 | 0.041 ± 0.000 | 0.048 ± 0.001 | 0.218 ± 0.002 |
| drran3 | 4.71 ± 0.01 | 0.839 ± 0.019 | 4.4 ± 0.4 | 0.178 ± 0.004 | 0.100 | 1.039 ± 0.001 | 0.632 ± 0.026 | 0.747 ± 0.012 | 5.1 ± 1.1 | 1.628 ± 0.079 | 0.946 ± 0.017 | 1.084 ± 0.032 | 0.014 ± 0.001 | 0.016 ± 0.001 | 0.075 ± 0.004 |
| drran4 | 4.60 ± 0.01 | 1.003 ± 0.014 | 7.2 ± 0.3 | 0.218 ± 0.003 | 0.119 | 1.034 ± 0.002 | 0.948 ± 0.027 | 0.750 ± 0.014 | 5.1 ± 0.3 | 1.778 ± 0.057 | 0.729 ± 0.012 | 1.297 ± 0.013 | 0.031 ± 0.000 | 0.035 ± 0.000 | 0.160 ± 0.001 |
| drran5 | 4.59 ± 0.01 | 0.735 ± 0.009 | 3.2 ± 0.6 | 0.160 ± 0.002 | 0.108 | 1.037 ± 0.002 | 0.509 ± 0.014 | 0.715 ± 0.036 | 4.9 ± 0.1 | 1.684 ± 0.054 | 0.985 ± 0.017 | 0.997 ± 0.018 | 0.017 ± 0.001 | 0.019 ± 0.001 | 0.087 ± 0.006 |
| drran6 | 4.61 ± 0.01 | 0.737 ± 0.006 | 3.3 ± 0.1 | 0.160 ± 0.002 | 0.111 | 1.047 ± 0.004 | 0.493 ± 0.010 | 0.770 ± 0.019 | 5.4 ± 0.1 | 1.763 ± 0.098 | 1.084 ± 0.014 | 1.074 ± 0.015 | 0.017 ± 0.001 | 0.019 ± 0.001 | 0.090 ± 0.003 |
| drran7 | 4.57 ± 0.05 | 1.034 ± 0.028 | 4.7 ± 0.4 | 0.226 ± 0.007 | 0.118 | 1.251 ± 0.010 | 1.026 ± 0.062 | 0.674 ± 0.010 | 4.0 ± 0.2 | 1.761 ± 0.094 | 0.692 ± 0.038 | 1.409 ± 0.038 | 0.027 ± 0.001 | 0.032 ± 0.001 | 0.148 ± 0.006 |
| drran8 | 4.63 ± 0.01 | 1.282 ± 0.024 | 8.4 ± 0.5 | 0.277 ± 0.005 | 0.150 | 0.980 ± 0.005 | 1.479 ± 0.057 | 0.758 ± 0.034 | 5.7 ± 1.1 | 1.751 ± 0.060 | 0.677 ± 0.034 | 1.501 ± 0.090 | 0.039 ± 0.009 | 0.045 ± 0.010 | 0.207 ± 0.047 |
| drran9 | 4.49 ± 0.01 | 0.751 ± 0.027 | 3.4 ± 0.5 | 0.167 ± 0.005 | 0.118 | 1.042 ± 0.001 | 0.541 ± 0.035 | 0.797 ± 0.041 | 2.7 ± 0.9 | 1.778 ± 0.068 | 1.157 ± 0.010 | 1.165 ± 0.014 | 0.018 ± 0.000 | 0.021 ± 0.000 | 0.095 ± 0.001 |
| 2dran1 | 4.71 ± 0.00 | 0.888 ± 0.016 | 6.9 ± 0.5 | 0.188 ± 0.004 | 0.110 | 1.079 ± 0.004 | 0.692 ± 0.026 | 0.653 ± 0.013 | 4.8 ± 0.6 | 1.805 ± 0.075 | 0.731 ± 0.048 | 1.342 ± 0.025 | 0.025 ± 0.001 | 0.028 ± 0.001 | 0.133 ± 0.003 |
| 2dran2 | 4.77 ± 0.01 | 0.745 ± 0.013 | 3.6 ± 0.8 | 0.156 ± 0.003 | 0.088 | 1.090 ± 0.006 | 0.479 ± 0.016 | 0.683 ± 0.018 | 5.7 ± 0.3 | 1.799 ± 0.066 | 1.102 ± 0.013 | 1.136 ± 0.015 | 0.015 ± 0.003 | 0.016 ± 0.003 | 0.078 ± 0.014 |
| 2dran3 | 4.75 ± 0.04 | 0.795 ± 0.014 | 3.7 ± 0.3 | 0.167 ± 0.004 | 0.099 | 1.053 ± 0.004 | 0.565 ± 0.028 | 0.735 ± 0.028 | 5.4 ± 0.5 | 1.491 ± 0.069 | 0.714 ± 0.193 | 1.006 ± 0.043 | 0.031 ± 0.021 | 0.034 ± 0.023 | 0.160 ± 0.109 |
| 2dran4 | 4.51 ± 0.01 | 0.898 ± 0.006 | 5.9 ± 0.9 | 0.199 ± 0.001 | 0.123 | 1.043 ± 0.003 | 0.801 ± 0.009 | 0.670 ± 0.045 | 6.2 ± 1.4 | 2.150 ± 0.085 | 0.997 ± 0.062 | 1.641 ± 0.053 | 0.037 ± 0.001 | 0.044 ± 0.001 | 0.197 ± 0.006 |
| 2dran5 | 4.62 ± 0.02 | 0.772 ± 0.027 | 2.8 ± 0.8 | 0.167 ± 0.006 | 0.093 | 1.060 ± 0.001 | 0.565 ± 0.042 | 0.662 ± 0.018 | 4.9 ± 0.3 | 1.893 ± 0.096 | 1.235 ± 0.019 | 1.280 ± 0.019 | 0.016 ± 0.002 | 0.019 ± 0.003 | 0.088 ± 0.012 |
| 2dran6 | 4.61 ± 0.04 | 0.740 ± 0.094 | 3.0 ± 1.2 | 0.160 ± 0.019 | 0.107 | 1.086 ± 0.020 | 0.506 ± 0.122 | 0.721 ± 0.027 | 5.7 ± 0.7 | 1.529 ± 0.190 | 1.206 ± 0.060 | 1.143 ± 0.052 | 0.026 ± 0.011 | 0.029 ± 0.012 | 0.136 ± 0.056 |
| 2dran7 | 4.51 ± 0.02 | 0.991 ± 0.006 | 3.9 ± 0.1 | 0.220 ± 0.001 | 0.106 | 1.029 ± 0.002 | 0.983 ± 0.010 | 0.673 ± 0.007 | 4.6 ± 0.5 | 1.958 ± 0.065 | 1.308 ± 0.022 | 1.471 ± 0.020 | 0.038 ± 0.000 | 0.044 ± 0.000 | 0.196 ± 0.002 |
| 2dran8 | 4.67 ± 0.00 | 1.134 ± 0.021 | 7.3 ± 0.2 | 0.243 ± 0.004 | 0.133 | 1.011 ± 0.001 | 1.152 ± 0.042 | 0.705 ± 0.013 | 5.2 ± 1.3 | 1.694 ± 0.054 | 0.844 ± 0.016 | 1.478 ± 0.022 | 0.034 ± 0.000 | 0.037 ± 0.000 | 0.174 ± 0.001 |
| 2dran9 | 4.56 ± 0.01 | 0.729 ± 0.028 | 2.8 ± 0.9 | 0.160 ± 0.006 | 0.088 | 1.045 ± 0.002 | 0.503 ± 0.036 | 0.670 ± 0.021 | 6.0 ± 1.3 | 1.891 ± 0.071 | 1.188 ± 0.015 | 1.183 ± 0.016 | 0.052 ± 0.001 | 0.059 ± 0.001 | 0.267 ± 0.004 |

- [`results/round6_table.md`](results/round6_table.md): this table.
- [`results/round6_specimen_summary.csv`](results/round6_specimen_summary.csv):
  per specimen, every number of round 6, including the peaks with 1 to 10
  frames averaged.
- [`results/round6_peak_per_clip.csv`](results/round6_peak_per_clip.csv): per
  filmed drop (tip and carriage peaks and their times, the rise after the
  peak).
- [`results/round6_integral_peak_per_drop.csv`](results/round6_integral_peak_per_drop.csv):
  per accelerometer drop.
- The round 5 tables (5 to 25 ms and restored-shape windows) are unchanged:
  [`results/round5_table.md`](results/round5_table.md),
  [`results/specimen_summary.csv`](results/specimen_summary.csv).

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

## How the impact, the initial velocity and the peak are found

- **Impact time (t50):** the moment the tip's downward velocity has dropped to
  half of its free-fall value, interpolated between frames. Only frames within
  120 px of the tip's rest position are searched.
- **Initial velocity:** mean over t50 − 25 ms to t50 − 5 ms (19 to 20 frames),
  unchanged since round 1. Frames more than 25 % away from the window median
  are dropped first.
- **Final velocity (round 6):** the largest 3-frame mean of the upward
  vertical velocity from t50 to t50 + 50 ms
  ([`round6_peak_velocity.py`](round6_peak_velocity.py)). Single-frame
  spikes more than 1 m/s from their neighbours after t50 are dropped first.
  The 3-frame mean is placed at the middle of its 3 frames. The carriage's
  peak is found the same way from its own track.
- **Ratio:** peak upward velocity / initial downward velocity, both vertical,
  per filmed drop, then averaged over the specimen's drops.
- **Earlier rounds:** 5 to 25 ms after t50 (rounds 1 to 4), and 6 ms around
  the moment the shape is restored for the 80° designs (round 5). Those
  windows are still in [`results/final_windows.csv`](results/final_windows.csv)
  and [`results/video_per_clip.csv`](results/video_per_clip.csv), which round
  6 does not change.

## How the accelerometer is integrated

[`velocity_analysis.py`](velocity_analysis.py), function `accel_drop`; the
peaks in [`round6_peak_velocity.py`](round6_peak_velocity.py), function
`accel_peaks`.

- **Data.** Every drop (1 to 20) of each tracked specimen: the 50 kHz
  waveforms rebuilt from the TP4 captures on Box
  ([`fetch_waveforms.py`](fetch_waveforms.py), the issue #114 recipe). The
  three axes of the top sensor are CH2, CH3 and CH4, with CH4 along the drop.
  Round 6 uses CH4 only.
- **Integration.** v(t) = v0 + ∫ a dt, trapezoidal, from the first sample of
  the record. g is taken off the vertical axis, since an accelerometer reads
  0 g in free fall.
- **Initial value.** v0 points straight down. Its size is the specimen's mean
  video initial velocity, carried forward in free fall from the middle of the
  video's initial window to the first sample of the record. The record starts
  about 2.5 ms before t50, when the pulse has already begun.
- **Impact time.** t50 is found on the integrated vertical velocity exactly as
  on the video.
- **Peak (round 6).** The integrated velocity is averaged over 3.1 ms, like
  the video, and read three ways: the largest value from t50 to t50 + 50 ms
  (whole record); the value where CH4, smoothed over 0.5 ms, falls below 10 %
  of its peak (pulse only); and the first local maximum after t50 that stands
  at least 0.02 m/s above the dips on either side (first peak).
- **Comparison.** Per specimen: the mean of the 20 integrated drops against
  the mean of the 3 filmed drops. The drran and 2dran clips were filmed at
  random drops, so a drop-by-drop pairing is not available for every clip.

## Caveats

- **The peak depends on the averaging.** Over 1 to 10 frames the mean peak
  changes by about 0.2 m/s on the 40° designs and 0.6 m/s on the 80° designs
  (see the sensitivity table); the conclusions do not.
- **The largest of a noisy series is biased up** by about its scatter, here
  about 0.03 m/s for a 3-frame mean.
- **On the 40° designs the peak is mostly the carriage's** (figure 25). The
  video measures the tip against the room, so the rebound of the drop
  carriage off the mat is part of every final velocity.
- **drran2's carriage track swings** by about ±0.4 m/s after impact on the two
  clips that use the carriage patch above the specimen; its carriage peak is
  the least certain.
- **The housing overlap on the 80° designs** (about 9 to 29 ms after impact)
  ends at least 4.7 ms before every peak, so no peak is taken on the
  overlapping housings.
- **Scale.**
  - The perceived height is hand-marked (±2 to 3 %), and the true height is
    the design value from the STL, not a caliper measurement.
  - Lens distortion and depth are not corrected: the two tips' initial speeds
    differ by up to 3 % on the same specimen (round 4, figure 13b), and the
    carriage needs its own scale factor k.
  - The ratio does not depend on any of this. The integrated velocities do,
    by about 0.05 m/s per 1 % of scale error, far less than their 0.2 to
    0.4 m/s offset.
- **The tracked point is the outside of the housing, not the sensor.** On the
  soft 80° designs the top tilts as it folds, so the housing's edge and the
  sensor inside it move a little differently.
- **Video and accelerometer comparisons are per specimen, not per drop.** The
  integrated drops (1 to 20) are not the same drops as the 3 filmed ones.

## Reproduce

```bash
pip install numpy scipy pandas matplotlib opencv-python-headless imageio-ffmpeg
python fetch_waveforms.py --raw /tmp/drop-raw --batches corny drran 2dran   # accelerometer CSVs -> _cache/
python round6_peak_velocity.py                    # round 6: figures 20 to 25, results/round6_*
```

Round 6 needs only the committed tracks and round 5 tables plus the
accelerometer CSVs, so the two lines above reproduce it. The full pipeline,
from the clips:

```bash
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
python round6_peak_velocity.py                    # round 6: figures 20 to 25
python restored_window_video.py --videos /tmp/vid # round 5 check video and stills (figure 19)
python qa_montage.py --videos /tmp/vid            # check sheets (figure 5)
python tracking_check_video.py --videos /tmp/vid  # round 4 check video and inset grid (figure 9)
python perceived_height_frames.py --videos /tmp/vid  # height frames (figure 10)
```

`rebound_window.py` needs a `results/video_per_clip.csv` for the impact times,
so on a fresh run delete `results/final_windows.csv` before the first
`velocity_analysis.py`.
