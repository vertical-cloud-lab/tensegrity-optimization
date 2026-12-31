# Round 8 (2026-12-31): e from the integrated accelerometer for every specimen, and the T180 vs I_reb front

Marcus asked on [issue #134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134)
(2026-12-31) to re-evaluate every specimen with e calculated by integration,
following Justin's method as far as possible, to redraw the transmissibility
vs I_reb graph used to show the optimization results, to say how the rankings
and the Pareto front change, and to state exactly how the integration is done.

**The graph** is the manuscript's front-evolution figure
(`figures/bo/t3-prism-bo-front-evolution.png`, drawn by
`scripts/figures/build_front_evolution_figure.py` on PR #150, branch
`claude/jmi-submission-20261229` at `1ad474c`): the 35 first-print articles
of batches 1 to 4, T180 against the mass-weighted rebound index
I_reb = m·e², with e the campaign's ballistic `e_rebound` of issue #94.

**Justin's method** is the one his corrected report of 2026-12-30 settles on
(its figure 1c): the vertical top accelerometer integrated from the mean video
initial velocity and read at the first local maximum after impact. That is
reading c of round 6, and this round runs the same code.

Script: [`round8_integral_e_all_specimens.py`](round8_integral_e_all_specimens.py).
Every number below is in [`results/round8_stats.json`](results/round8_stats.json).

## Short answer

- **e by integration is about 12 times the ballistic e** (median over the 35
  articles): 0.19 to 0.42, against 0.014 to 0.063. I_reb is 697 to 3475 mg
  instead of 3.9 to 76 mg.
- **The front changes almost completely.** Of the five published members
  (corny7, corny6, drran5, drran3, r2d2c6), only corny7 and drran5 stay. The
  integral front is corny7, corny9, 6lhxfy, ajhby6, drran2, drran5 and corny2.
- **Two of the new members are fragile.** corny9 is on the front by 1 mg out of
  2970 (its drop-to-drop standard error is 38 mg). corny2 is on it because its
  video initial velocity is the highest of the 27 filmed specimens. With one
  initial velocity for every specimen, both leave and drran1 joins. corny7,
  6lhxfy, ajhby6, drran2 and drran5 are on the front either way.
- **The rankings change.** The I_reb ranks of the 35 articles agree only
  loosely (Spearman ρ = 0.38), and 27 of the 35 change Pareto layer. corny6
  goes from 8th lowest I_reb to the highest; corny2 goes from 26th to the
  lowest.
- **The two objectives now conflict.** e from the integral falls as T180 rises
  (ρ = −0.66; −0.38 for the ballistic e). Under the integral, corny7, the
  record attenuator, has the third-highest rebound index of the 35. It stays on
  the front only because it has the lowest T180.
- **The integral ranks the filmed articles like the video does; the ballistic e
  does not.** On the 18 articles with a tracked video (drran, corny), the I_reb
  ranks agree with the video's at ρ = 0.84 for the integral and ρ = 0.39
  (p = 0.11) for the ballistic e. The integral e reads 0.06 higher than the
  video e on average.
- **The batches recommended by the optimizer barely improve the integral
  front.** The hypervolume grows by 1.0 %, 1.7 % and 10.4 % after batches 2, 3
  and 4, against 15.3 %, 0.9 % and 34.4 % with the ballistic e. The best I_reb
  goes from 977 mg (seeds) to 933 mg after batch 3 and 697 mg after batch 4,
  and that last step is corny2 alone.

## How e is calculated by integration

For each drop of each specimen:

1. **Signal:** CH4, the vertical axis of the triaxial top accelerometer (in G,
   positive up), as recorded at 1.25 MHz and resampled to 50 kHz with
   `scipy.signal.resample_poly` ([`fetch_waveforms.py`](fetch_waveforms.py):
   no zeroing, no filter). On r2d2c9 the sensor sits a quarter turn round, so
   CH3 is its vertical axis (found on issue #114; checked again below).
2. **Acceleration:** a(t) = 9.81·CH4(t) − 9.81 m/s². The sensor reads specific
   force; subtracting 1 G leaves the kinematic acceleration.
3. **Velocity:** v(t) = v_start + ∫ a dt, a cumulative trapezoidal integral
   from the first sample of the record (t = 0, about 2.8 ms before impact; the
   records start after the pulse has begun).
4. **Initial velocity:** v0 is the specimen's mean video initial speed over its
   3 filmed drops (round 6). It is the speed at the centre of the video's
   pre-impact window, 15 ms before impact, so it is carried to t = 0 by free
   fall: v_start = −(v0 + 9.81 m/s² × (15 ms − t50)). Because t50 depends on
   v_start, steps 3 to 5 are repeated three times.
   - The 27 tracked specimens (corny, drran, 2dran) use their own v0
     (4.49 to 4.86 m/s).
   - The other 36 (seed, r2d2c, dran3, 1sne) have no tracked video. They use
     the mean of the 27, **4.62 m/s**. In the 35-article front figure, that is
     18 articles with their own v0 (drran, corny) and 17 with 4.62 m/s (seed,
     r2d2c).
5. **Impact time t50:** the moment the downward velocity has fallen to half of
   |v_start|, the same definition as in the video analysis.
6. **Smoothing:** a centred 3.1 ms moving mean (156 samples, the length of
   3 video frames), as for the video peaks of round 6.
7. **Final velocity v_f:** the first local maximum after t50, within 50 ms of
   it, that is upward (v > 0) and stands at least 0.02 m/s above the dips on
   either side (`scipy.signal.find_peaks` with `prominence=0.02`).
8. **e for the drop:** e = v_f / v0.

Then, per specimen:

- **e** is the mean over drops 3 to 20, the campaign's stabilized drops (round 6
  averaged drops 1 to 20; see the sensitivity table).
- **I_reb = 1000·m·e²** in mg, with m the weighed mass from the campaign
  tables, exactly as the campaign computes it from its ballistic e.
- **T180** is the campaign's value, unchanged. For the seed batch it averages
  all 101 drops, as in the manuscript.
- **Fronts and hypervolumes** use the campaign's own `pareto_mask` and
  `hypervolume` (copied from `scripts/figures/campaign_data.py`). The script
  first rebuilds the published front from the ballistic e and stops unless it
  matches `t3-prism-bo-front-evolution-me2.csv` after every batch.

Steps 2 to 7 are `velocity_analysis.accel_drop` and
`round6_peak_velocity.first_peak`, unchanged. On the 27 tracked specimens,
over drops 1 to 20, this round reproduces round 6's first-peak velocities to
within 0.0001 m/s.

## Which specimens

| batch | specimens | in the front figure | v0 | used here |
|---|---|---|---|---|
| 1, Sobol seeds | 6lhxfy, 6nheas, 9hhbkp, ajhby6, amdjwm, autv5r, bag26v, bpx68c, nvxsrv | 8 (not amdjwm, which has no weighed mass) | 4.62 m/s | yes; amdjwm gets e but no I_reb |
| 2 | r2d2c1 to r2d2c9 | 9 | 4.62 m/s | yes |
| 3, print 1 | drran1 to drran9 | 9 | own video | yes |
| 3, print 2 | 2dran1 to 2dran9 | no (reprints) | own video | yes, panel d of figure 30 |
| 3, print 3 | dran31 to dran39 | no (reprints) | 4.62 m/s | yes, panel d of figure 30 |
| 4 | corny1 to corny9 | 9 | own video | yes |
| replicate plate 1 | 1sne21 to 1sne83 (copies of corny2, 7 and 8) | no | 4.62 m/s | computed, not used |

All 63 sessions were fetched from Box (drops 1 to 20). The seed and r2d2c Box
ids come from the issue #114 every-specimen folder (branch
`claude/issue-114-20261013-1726`) and are now in `box-ids/accel/`.

**Why the 1sne plate is left out.** Its trigger channel (CH5) had an
intermittent cable fault from 1sne22 drop 11 to the end of 1sne72 (PR #86,
`data/drop-tests/1sne-checkin/ch5-fault-and-replicates.md`), so most of those
captures hold no impact. On 1sne73 and 1sne81 to 1sne83 the records are
complete, but the first local maximum lands on small bumps on the rising slope
in many drops: v_f scatters by 0.45 to 0.82 m/s from drop to drop, against at
most 0.18 m/s on any campaign specimen. Its values are in the CSV, flagged by
batch.

## Checks

- **Round 6 reproduced** to 0.0001 m/s (above).
- **Vertical axis.** Over the first 15 ms of the record, the vertical channel
  gains 1.00 to 1.19 times the velocity the base plate's CH5 gains, on all 54
  campaign sessions. On r2d2c9, CH3 gains 6.14 m/s and CH4 0.46 m/s, against
  5.22 m/s on CH5, so CH3 is used.
- **The first peak on every drop** (figure 32). On the 54 campaign sessions the
  picks cluster tightly: the drop-to-drop SD of e is 0.002 to 0.037 (median
  0.005). Three specimens have two candidate peaks of similar height, and the
  pick alternates between them: bag26v (8.7 or 14.1 ms), corny3 (6 or 11 ms)
  and corny5 (3.4 to 5.9 ms, the largest SD, 0.037).

![](figures/32_integral_traces_all_specimens.png)

## The front with the integral e

Figure 29 is the manuscript figure with the integral e and nothing else
changed (`figures/29_front_evolution_integral_e.{png,pdf}`, same size and
style). Figure 30 puts it next to the published version and two variants:

![](figures/30_front_ballistic_vs_integral.png)

- **a.** As published (ballistic e). The script reproduces it exactly.
- **b.** Integral e with Justin's v0 (own video v0 where it exists, 4.62 m/s
  otherwise).
- **c.** Integral e with one v0, 4.62 m/s, for every specimen. This treats all
  35 articles alike.
- **d.** All 53 campaign prints with a weighed mass, first prints and reprints,
  as in b.

Front after batch 4:

| | members (in order of T180) |
|---|---|
| published, ballistic e | corny7, corny6, drran5, drran3, r2d2c6 |
| integral, Justin's v0 (b) | corny7, corny9, 6lhxfy, ajhby6, drran2, drran5, corny2 |
| integral, one v0 (c) | corny7, 6lhxfy, ajhby6, drran1, drran2, drran5 |
| integral, all 53 prints (d) | corny7, corny9, 6lhxfy, ajhby6, drran2, drran5, 2dran3, corny2 |

- **Stay:** corny7, which has the lowest T180 and so is on every front, and
  drran5.
- **Leave:** corny6 (the highest integral e of the 35, 0.423), drran3 and
  r2d2c6.
- **Join:** the Sobol seeds 6lhxfy and ajhby6, drran2, and in b also corny9
  and corny2.
- **corny9** has I_reb 2970 mg against corny7's 2972 mg. It is on the front by
  that 1 mg, far inside the drop-to-drop standard error of either (37 to
  38 mg). This is a tie, not a result.
- **corny2** has the lowest integral e (0.186) because its video v0, 4.86 m/s,
  is the highest of the 27 filmed specimens. A larger v0 lowers v_f by the
  same amount and then divides it by more. With 4.62 m/s its e is 0.248, its
  I_reb 1242 mg, and it is off the front (panel c).

How the integral front grew batch by batch
([`results/round8_front_evolution_integral_e.csv`](results/round8_front_evolution_integral_e.csv);
the published table is `t3-prism-bo-front-evolution-me2.csv` on PR #150):

| after batch | front (integral, Justin's v0) | entered | left | HV gain | best I_reb (mg) |
|---|---|---|---|---|---|
| 1 (Sobol) | 6lhxfy ajhby6 bag26v | | | | 977 |
| 2 (r2d2c) | 6lhxfy ajhby6 r2d2c2 r2d2c6 | r2d2c2 r2d2c6 | bag26v | +1.0 % | 969 |
| 3 (drran) | 6lhxfy ajhby6 drran2 drran5 | drran2 drran5 | r2d2c2 r2d2c6 | +1.7 % | 933 |
| 4 (corny) | corny7 corny9 6lhxfy ajhby6 drran2 drran5 corny2 | corny2 corny7 corny9 | | +10.4 % | 697 |

- **Published, for comparison:** HV gains of +15.3 %, +0.9 % and +34.4 %, and a
  best I_reb of 8.11, 3.87, 3.87 and 3.87 mg.
- **With one v0:** +1.0 %, +3.6 % and +8.2 %, and a best I_reb of 977, 969, 875
  and 875 mg (drran5 from batch 3 on).
- **Hypervolume reference:** (1.35, 3500 mg), just above the largest integral
  I_reb of the 35 (3475 mg). The campaign's (1.35, 50 mg) sits below every
  integral value. Hypervolumes in the two forms are not comparable; only the
  percentage gains are.

## Rankings

![](figures/31_e_integral_vs_ballistic_and_ranks.png)

- **e:** the integral and ballistic e rank the 54 campaign prints in a loosely
  similar order (ρ = 0.42), and the 35 articles at ρ = 0.40.
- **I_reb, the 35 articles:** ρ = 0.38, or 0.32 (p = 0.08) without the four 80°
  designs. 27 of the 35 move to a different Pareto layer.
- **The largest moves** (I_reb rank, 1 = lowest, ballistic → integral):
  corny6 8 → 35, corny2 26 → 1, drran1 35 → 17, drran2 29 → 10, corny5 21 → 3,
  corny3 24 → 4, r2d2c9 13 → 30, 6lhxfy 32 → 20.
- **Against T180:** e from the integral falls as T180 rises (ρ = −0.66), as the
  video ratio does (ρ = −0.65, round 6). The ballistic e does so only weakly
  (ρ = −0.38). For I_reb: ρ = −0.59 against −0.39.
- **By batch** (median integral e of the front-figure articles): seeds 0.303,
  batch 2 0.278, batch 3 0.260, batch 4 0.256.

The full ranking of the 35, lowest integral I_reb first (* = v0 of 4.62 m/s,
no tracked video; every specimen, with more columns, is in
[`results/round8_table.md`](results/round8_table.md) and
[`results/round8_specimen_summary.csv`](results/round8_specimen_summary.csv)):

| article | batch | v0 (m/s) | v_f (m/s) | t_f (ms) | e, integral | e, ballistic | T180 | mass (g) | I_reb, integral (mg) | I_reb, ballistic (mg) | rank, integral | rank, ballistic | front, integral | front, ballistic |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| corny2 | 4 | 4.86 | 0.90 | 4.3 | 0.186 ± 0.005 | 0.0305 | 1.085 | 20.21 | 697 | 18.8 | 1 | 26 | yes |  |
| drran5 | 3 | 4.59 | 1.00 | 3.5 | 0.217 ± 0.004 | 0.0167 | 1.037 | 19.88 | 933 | 5.6 | 2 | 5 | yes | yes |
| corny5 | 4 | 4.72 | 1.01 | 4.9 | 0.214 ± 0.037 | 0.0276 | 1.088 | 20.58 | 943 | 15.6 | 3 | 21 |  |  |
| corny3 | 4 | 4.75 | 1.03 | 7.0 | 0.217 ± 0.006 | 0.0291 | 1.071 | 20.15 | 945 | 17.0 | 4 | 24 |  |  |
| r2d2c6 | 2 | 4.62* | 1.04 | 3.5 | 0.225 ± 0.005 | 0.0142 | 1.055 | 19.11 | 969 | 3.9 | 5 | 1 |  | yes |
| bag26v | 1 | 4.62* | 0.99 | 14.1 | 0.214 ± 0.018 | 0.0241 | 1.062 | 21.42 | 977 | 12.4 | 6 | 17 |  |  |
| drran3 | 3 | 4.71 | 1.08 | 4.2 | 0.229 ± 0.005 | 0.0142 | 1.039 | 19.92 | 1040 | 4.0 | 7 | 2 |  | yes |
| drran6 | 3 | 4.61 | 1.07 | 3.7 | 0.233 ± 0.003 | 0.0166 | 1.047 | 19.24 | 1045 | 5.3 | 8 | 4 |  |  |
| corny4 | 4 | 4.66 | 1.06 | 6.1 | 0.228 ± 0.005 | 0.0140 | 1.048 | 20.56 | 1064 | 4.1 | 9 | 3 |  |  |
| drran2 | 3 | 4.50 | 1.14 | 3.5 | 0.252 ± 0.002 | 0.0407 | 1.034 | 19.33 | 1231 | 32.0 | 10 | 29 | yes |  |
| r2d2c2 | 2 | 4.62* | 1.22 | 7.0 | 0.265 ± 0.005 | 0.0210 | 1.041 | 17.96 | 1260 | 7.9 | 11 | 9 |  |  |
| r2d2c3 | 2 | 4.62* | 1.21 | 3.2 | 0.261 ± 0.004 | 0.0201 | 1.334 | 18.63 | 1268 | 7.5 | 12 | 7 |  |  |
| drran9 | 3 | 4.49 | 1.17 | 3.6 | 0.260 ± 0.003 | 0.0180 | 1.042 | 19.34 | 1304 | 6.3 | 13 | 6 |  |  |
| corny1 | 4 | 4.70 | 1.20 | 5.5 | 0.256 ± 0.007 | 0.0287 | 1.046 | 20.20 | 1324 | 16.6 | 14 | 23 |  |  |
| r2d2c4 | 2 | 4.62* | 1.27 | 3.3 | 0.275 ± 0.003 | 0.0223 | 1.185 | 19.33 | 1461 | 9.6 | 15 | 15 |  |  |
| ajhby6 | 1 | 4.62* | 1.26 | 4.9 | 0.273 ± 0.008 | 0.0199 | 1.013 | 20.53 | 1533 | 8.1 | 16 | 10 | yes |  |
| drran1 | 3 | 4.53 | 1.29 | 9.0 | 0.284 ± 0.011 | 0.0627 | 1.033 | 19.31 | 1561 | 75.9 | 17 | 35 |  |  |
| drran4 | 3 | 4.60 | 1.30 | 8.9 | 0.282 ± 0.003 | 0.0306 | 1.034 | 19.92 | 1586 | 18.6 | 18 | 25 |  |  |
| nvxsrv | 1 | 4.62* | 1.31 | 7.4 | 0.284 ± 0.006 | 0.0266 | 1.028 | 20.66 | 1664 | 14.6 | 19 | 19 |  |  |
| 6lhxfy | 1 | 4.62* | 1.42 | 23.3 | 0.308 ± 0.006 | 0.0504 | 0.893 | 18.50 | 1752 | 46.9 | 20 | 32 | yes |  |
| r2d2c5 | 2 | 4.62* | 1.28 | 3.4 | 0.278 ± 0.002 | 0.0191 | 1.152 | 23.47 | 1807 | 8.6 | 21 | 14 |  |  |
| r2d2c7 | 2 | 4.62* | 1.47 | 15.5 | 0.317 ± 0.005 | 0.0440 | 0.948 | 18.51 | 1864 | 35.8 | 22 | 31 |  |  |
| r2d2c1 | 2 | 4.62* | 1.44 | 6.8 | 0.313 ± 0.014 | 0.0206 | 0.994 | 19.38 | 1894 | 8.2 | 23 | 11 |  |  |
| drran7 | 3 | 4.57 | 1.41 | 7.5 | 0.308 ± 0.009 | 0.0273 | 1.251 | 20.06 | 1899 | 14.9 | 24 | 20 |  |  |
| r2d2c8 | 2 | 4.62* | 1.43 | 6.1 | 0.309 ± 0.004 | 0.0264 | 1.070 | 19.98 | 1908 | 14.0 | 25 | 18 |  |  |
| 9hhbkp | 1 | 4.62* | 1.39 | 5.7 | 0.301 ± 0.003 | 0.0215 | 1.018 | 21.62 | 1960 | 10.0 | 26 | 16 |  |  |
| bpx68c | 1 | 4.62* | 1.44 | 9.9 | 0.311 ± 0.005 | 0.0204 | 1.011 | 20.23 | 1961 | 8.5 | 27 | 12 |  |  |
| drran8 | 3 | 4.63 | 1.48 | 10.0 | 0.319 ± 0.014 | 0.0389 | 0.980 | 19.32 | 1969 | 29.2 | 28 | 28 |  |  |
| autv5r | 1 | 4.62* | 1.41 | 13.0 | 0.305 ± 0.008 | 0.0268 | 1.040 | 22.04 | 2053 | 15.8 | 29 | 22 |  |  |
| r2d2c9 | 2 | 4.62* | 1.65 | 6.9 | 0.357 ± 0.003 | 0.0218 | 1.053 | 17.91 | 2285 | 8.5 | 30 | 13 |  |  |
| 6nheas | 1 | 4.62* | 1.66 | 7.1 | 0.359 ± 0.004 | 0.0402 | 0.997 | 21.73 | 2796 | 35.2 | 31 | 30 |  |  |
| corny9 | 4 | 4.55 | 1.78 | 26.3 | 0.391 ± 0.011 | 0.0622 | 0.877 | 19.46 | 2970 | 75.3 | 32 | 34 | yes |  |
| corny7 | 4 | 4.52 | 1.76 | 37.8 | 0.389 ± 0.010 | 0.0319 | 0.803 | 19.62 | 2972 | 20.0 | 33 | 27 | yes | yes |
| corny8 | 4 | 4.52 | 1.85 | 36.9 | 0.410 ± 0.010 | 0.0598 | 0.954 | 19.64 | 3301 | 70.1 | 34 | 33 |  |  |
| corny6 | 4 | 4.53 | 1.91 | 30.9 | 0.423 ± 0.010 | 0.0197 | 0.911 | 19.45 | 3475 | 7.5 | 35 | 8 |  | yes |

e is the mean ± SD over drops 3 to 20; t_f is the median time of the first peak
after impact.

## Which ranking is closer to the video?

The 18 front-figure articles with a tracked video (drran1 to drran9, corny1 to
corny9) can be checked against the video e of round 6 (peak upward velocity
over initial velocity, vertical):

| | I_reb ranks vs the video's (Spearman ρ) | front among the 18 | members shared with the video front |
|---|---|---|---|
| video (round 6) | | corny7, corny9, corny6, corny8, drran8, drran1, drran2, corny3 | |
| integral, Justin's v0 | 0.84 (p = 0.00002) | corny7, corny9, drran8, drran1, drran2, drran5, corny2 | 5 of 7 |
| integral, one v0 | 0.86 | corny7, drran8, drran1, drran2, drran5 | 4 of 5 |
| ballistic | 0.39 (p = 0.11) | corny7, corny6, drran5, drran3 | 2 of 4 |

The integral e is 0.062 ± 0.026 higher than the video e on these 18, which is
the +0.34 m/s overshoot of round 6 divided by v0.

## Repeatability across prints

Batch 3 was printed three times (drran, 2dran, dran3: the same nine designs),
so the spread between prints of one design can be set against the spread
between designs:

| | SD between the prints of a design | SD between the nine design means | share of variance from the design (ICC, one print) | ρ, drran vs 2dran | ρ, drran vs dran3 |
|---|---|---|---|---|---|
| e, integral (Justin's v0) | 0.023 | 0.033 | 0.65 | 0.70 | 0.72 |
| e, integral (one v0) | 0.024 | 0.030 | 0.54 | 0.68 | 0.57 |
| e, ballistic | 0.012 | 0.008 | 0.10 | −0.18 | 0.27 |

The integral e repeats from print to print; the ballistic e mostly does not.
(T180 within batch 3 has an ICC of 0.06, because the nine batch-3 designs
differ little in T180.)

## Sensitivity

| choice | front after batch 4 | ρ of e with the version above (35 articles) |
|---|---|---|
| as above: Justin's v0, drops 3 to 20, 1 G subtracted | corny7 corny9 6lhxfy ajhby6 drran2 drran5 corny2 | |
| one v0 (4.62 m/s) for every specimen | corny7 6lhxfy ajhby6 drran1 drran2 drran5 | 0.94 |
| drops 1 to 20 (as in round 6) | the same, plus bag26v | 0.998 |
| no 1 G subtraction in step 2 | 10 members: adds r2d2c7, drran8 and r2d2c1 | 0.98 |

Leaving out the 1 G subtraction adds 9.81 m/s² × t_f to v_f, so it moves the
late peaks most: +0.06 to +0.09 in e for corny6 to corny9 and 6lhxfy (peaks at
23 to 38 ms), against +0.01 to +0.02 for peaks at 3 to 5 ms. The records start
after the pulse has begun, so they hold no quiet stretch that would show
which baseline is right. Justin's method subtracts 1 G, and so does every
number above.

## What this means for the optimization

1. **The front and the ranking change with e from integration.** Only 2 of the
   5 published members stay, and I_reb ranks agree with the published ones
   only loosely (ρ = 0.38). The result is not a re-labelling of the published
   front.
2. **The rebound objective now rewards stiffness, and T180 rewards softness.**
   The soft 80° designs, which looked good on both objectives with the
   ballistic e, have the highest integral e of all (0.39 to 0.42). corny7 is
   still on the front, as the lowest T180, but with the third-highest rebound
   index. That is the same picture the video gave (rounds 6 and 7, and
   Justin's report): on the 40° designs the tip's peak velocity follows the
   carriage coming back up off the mat, and the soft designs spring back.
3. **The batches the optimizer recommended improve the integral front little.**
   Batches 2 and 3 move the hypervolume by 1 to 2 % each. The best rebound
   index improves by 4.5 % by batch 3. Batch 4 adds the lowest T180 (corny7)
   and the lowest I_reb (corny2), but the latter rests on corny2's video v0.
   The batch medians of e fall from 0.30 to 0.26.
4. **This is not what the optimizer would have done with the integral e.**
   Batches 2 to 4 were recommended under the ballistic E_reb. Saying what it
   would have recommended needs the surrogate refitted on the integral values,
   which this round does not do.
5. **If the paper keeps a rebound objective, the integral e is better supported
   than the ballistic e.** It ranks the 18 filmed articles like the video
   (ρ = 0.84 against 0.39), and it repeats across prints (ICC 0.65 against
   0.10). Its known faults:
   - It reads about 0.06 high in e.
   - The overshoot in velocity differs between soft and stiff designs (round 6:
     +15 % against +43 %).
   - The low-rebound end of the front depends on the initial velocity used
     (corny2 in or out), and the late peaks depend on the 1 G baseline.
   - Justin's point that the ratio mostly sorts specimens by stiffness, because
     the carriage does work on them, applies to any accurate e, integral or
     video.

## Files

- [`round8_integral_e_all_specimens.py`](round8_integral_e_all_specimens.py):
  everything in this round. It needs every specimen's waveform CSV in
  `_cache/waveforms` (`python fetch_waveforms.py --raw /tmp/drop-raw`).
- [`results/round8_specimen_summary.csv`](results/round8_specimen_summary.csv):
  all 63 specimens (e, v_f, t_f, I_reb in every version, T180, mass, front,
  Pareto layer, rank, axis-check gains).
- [`results/round8_integral_per_drop.csv`](results/round8_integral_per_drop.csv):
  every drop (1 to 20) of every specimen.
- [`results/round8_front_evolution_integral_e.csv`](results/round8_front_evolution_integral_e.csv),
  [`results/round8_front_evolution_integral_e_one_v0.csv`](results/round8_front_evolution_integral_e_one_v0.csv),
  and [`results/round8_front_evolution_ballistic_check.csv`](results/round8_front_evolution_ballistic_check.csv)
  (the published table, rebuilt).
- [`results/round8_table.md`](results/round8_table.md) and
  [`results/round8_stats.json`](results/round8_stats.json).
- [`inputs/campaign/`](inputs/campaign/): the drop-results tables, print keys
  and published front table, copied unchanged from `manuscript/data/` on PR #150
  (`1ad474c`), and the 1sne check-in summary and key from PR #86
  (`data/drop-tests/1sne-checkin/` at `f6471ad`).
- Figures 29 to 32 in [`figures/`](figures/).

## Not done

- **No surrogate refit and no new recommendations** with the integral e.
- **The manuscript is not changed.** Figure 29 is a drop-in version of its
  figure; PR #150 is untouched.
- **The 1sne plate is not used** (see "Which specimens").
- **T180 is unchanged** (campaign tables).
