# Round 7 (2026-12-28): center of mass, the specimen relative to the carriage, and the integral for the optimizer

Marcus asked three things on
[issue #134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134)
on 2026-12-28, after Justin's report of 2026-12-19:

1. Is the integrated accelerometer (Pearson r = 0.88 against the video in
   round 6) close and consistent enough to use in the optimization metric?
2. Is his reasoning on the mass-weighted index m·e² right? The base of the
   specimen is constrained once the carriage lands, so the specimen behaves
   like a spring-mass-damper driven by an impulse; the carriage may do work
   on it; and e may come out above 1.
3. Has the repository looked at the velocity of the specimen's center of mass
   (COM)? If the COM stays at half the height, is its final velocity half the
   tip's, and what would that change?

Here e is a final/initial vertical velocity ratio, m the specimen mass
(19.24 to 20.58 g, issue #114 table), and T180 the transmissibility of
issue #114. "40° designs" are the 23 specimens that barely deform; "80°
designs" are corny6 to corny9, which deform significantly (round 5). All
velocities are vertical, + up, 3-frame (3.1 ms) means, and each peak is the
largest value from impact (t50) to 50 ms after it, as in round 6.

Script: [`round7_center_of_mass.py`](round7_center_of_mass.py). It reads the
committed tip and carriage tracks (rounds 4 and 5) and the accelerometer
records (re-fetched with [`fetch_waveforms.py`](fetch_waveforms.py)); no
tracking was redone. Every number below is in
[`results/round7_stats.json`](results/round7_stats.json).

## Short answers

- **Center of mass.** It was raised on #94 (Marcus's notes of 2026-09-21,
  Justin's suggestion of 2026-09-22 to average the top and bottom
  accelerations) but never computed before this round.
  - v_COM = v_tip / 2 holds only if the base is at rest. Then e and m·e² are
    multiplied by 1/2 and 1/4 for every specimen, so the ranking does not
    change at all.
  - The base is not at rest: the bottom joints sit on the carriage, which
    moves up at 0.62 to 0.88 m/s after impact. So v_COM = (v_tip +
    v_carriage) / 2.
  - With that, e_COM = 0.145 to 0.220. The 80° designs still have the highest
    ratio, but the gap shrinks: 0.206 against 0.165 on average (the tip ratio
    gives 0.354 against 0.184). e_COM still falls as T180 rises, slightly more
    clearly than the tip ratio: Spearman ρ = −0.72 (tip: −0.65).
- **Your reasoning on m·e².** The spring-mass-damper picture is right, and so
  is the carriage doing work. e > 1 does not happen: e_tip is at most 0.39 in
  all 81 filmed drops and e_COM at most 0.23. On this rig the ratio sorts the
  specimens mainly by stiffness. A stiff specimen rides the carriage and the
  mat absorbs the impact, so it scores a low ratio without absorbing much
  itself. A soft one isolates the top (lower T180) and then springs back.
- **The integral for the optimizer.** Usable for ranking only, with known
  errors. Much of the r = 0.88 comes from the gap between the four 80°
  designs and the rest. Among the 40° designs it puts 75 % of the pairs in
  the same order as the video (Spearman ρ = 0.67). Its error is consistent
  from drop to drop but not from specimen to specimen.

## 1. Center of mass

### Earlier discussion

- Marcus, 2026-09-15 and 2026-09-21 on #94 (notes digitized as
  `docs/rebound-energy-notes.md` on branch `claude/issue-94-20260922-1958`):
  the rebound-energy formula assumes velocities at the COM and a body that
  moves uniformly, and our test breaks both.
- Claude's reply of 2026-09-15 on #94 called the COM concern minor *for the
  ballistic method*, because a flight time does not depend on where the
  sensor sits. That argument no longer applies: since round 6 the final
  velocity is the tip's peak velocity, measured directly.
- Justin, 2026-09-22 on #94: approximate the COM acceleration by the mean of
  the top and bottom accelerations.
- The Edison objectives review (task `3e398131`, August 2026) noted that the
  top sensor is on one vertex, not at the COM.

Nobody computed a COM velocity. Searched: this branch (ripgrep), every branch
(blobless mirror, `git log -G` on `*.md`, `*.tex`, `*.py`), and issue and PR
comments (`gh search issues --match comments`).

### How it is computed

The T3 prism's mass is close to symmetric about mid-height: three joints at
the top, three at the bottom, and three struts whose own centers of mass are
at their midpoints. For a rigid strut, the midpoint moves at the mean of its
two ends' velocities, whatever the strut does. So

v_COM(t) = W · v_tip(t) + (1 − W) · v_carriage(t), with W = 0.5,

where v_tip is the tracked wired tip and v_carriage is the carriage, on which
the bottom joints sit. Assumptions: all three top joints move vertically like
the tracked one, and the bottom joints stay on the carriage. Marcus's form,
v_COM = v_tip / 2, is the case v_carriage = 0.

Check: in free fall, tip minus carriage is −0.003 ± 0.042 m/s over the 81
clips, so the two tracks share one scale.

![](figures/26_com_velocity_traces.png)

*Figure 26: tip (blue), carriage (dashed), COM (purple, peak marked) and tip
minus carriage (red dotted) for every filmed drop.*

### Results

| | 40° designs (23) | 80° designs (4) |
|---|---|---|
| tip peak (m/s) | 0.68 to 1.28 | 1.41 to 1.75 |
| COM peak (m/s) | 0.68 to 0.93 | 0.82 to 0.99 |
| time of the COM peak (ms after t50) | 2.7 to 9.1 | 26.6 to 37.5 |
| carriage velocity at that moment, share of the COM peak | 92 % on average (64 to 111 %) | 27 % (23 to 33 %) |
| e_tip = tip peak / tip initial | 0.143 to 0.277 | 0.312 to 0.387 |
| e_COM = COM peak / COM initial | 0.145 to 0.203 (mean 0.165) | 0.181 to 0.220 (mean 0.206) |
| e_COM² (share of the COM's kinetic energy kept) | 0.021 to 0.041 | 0.033 to 0.048 |

- **The stiff designs' COM is the carriage.** At their COM peak the carriage
  supplies 92 % of the velocity on average. The carriage on its own keeps
  e_carriage = 0.137 to 0.195 (e² = 0.019 to 0.038).
- **On the soft designs, most of the COM peak is the specimen's own
  spring-back.** When their COM peaks, the carriage is moving up at only 0.22
  to 0.32 m/s.
- **Ranking.** e_COM and e_tip agree closely (Spearman ρ = 0.90). The mean
  move is 2.1 places, and 6 of 27 specimens move 3 or more. The largest move
  (13 places) is drran2, whose carriage track oscillates (round 6), so its
  COM peak is the least certain. m·e_COM² against m·e_tip²: ρ = 0.89.
- **Against T180** (figure 27b): ρ = −0.72 (p = 3 × 10⁻⁵); the tip ratio gives
  −0.65. Within the 40° designs: ρ = −0.57 (p = 0.004), against −0.44.
  m·e_COM²: ρ = −0.70. With W = 0.4 or 0.6 instead of 0.5: ρ = −0.65 or −0.72.

![](figures/27_ratios_tip_com_relative_vs_T180.png)

*Figure 27: the tip ratio (round 6), the COM ratio and the specimen-alone
ratio (section 2) against T180, on the same vertical scale.*

## 2. Is the COM velocity the "unconstrained" final velocity?

Mostly, yes. The COM velocity is the specimen's momentum per unit mass, which
is what a coefficient of restitution is defined on. It leaves out the
vibration that inflates the tip's peak.

It is also close to the speed at which a specimen held down only by contact
would leave the carriage:

- The contact force on the bottom joints is m·(a_COM + g). It falls below the
  weight once the COM velocity peaks, and to zero once the COM slows by more
  than 1 g.
- On the 80° designs the top slows from its peak far harder than 1 g (from
  1.4 to 2.2 m/s to below 0.6 m/s within 4 to 7 ms, round 5). So the contact
  would go slack within about a millisecond of the COM peak.
- On the 40° designs the COM follows the carriage. After its own peak the
  carriage slows at a median 1.7 g (10th to 90th percentile 1.3 to 2.0 g), so
  a loose specimen would leave it right after the carriage's peak.

Justin's report says the specimens are fixed to the carriage, so this is the
"if it were unconstrained" case Marcus describes, not what happened.

**But the COM velocity still includes the carriage's rebound**, which belongs
to the carriage and the mat, not to the specimen. To compare specimens
without it, take the tip relative to the carriage:

e_rel = (v_tip − v_carriage) at its peak / the carriage's whole velocity change.

The carriage's change (5.11 to 5.61 m/s) is the speed at which the base is
pulled out from under the specimen. (For the COM, the relative velocity is
exactly half the tip's, so the ranking is the same.)

- **80° designs:** relative peak 1.19 to 1.52 m/s, e_rel = 0.233 to 0.296.
  They return about a quarter of the relative speed, which is 5 to 9 % of the
  relative kinetic energy.
- **40° designs:** relative peak 0.12 to 0.71 m/s, e_rel = 0.021 to 0.133.
  These are small, and the peak is not always well defined: on 7 specimens it
  comes within 2.6 ms of t50, where the two tracks' timing matters, and on 4
  it comes more than 30 ms after t50.
- Against T180: ρ = −0.65 (figure 27c).

## 3. Marcus's reasoning on m·e²

**"A spring-mass-damper with an input impulse."** Right. Strictly, it is driven
by the base's motion rather than a force: the carriage changes velocity by
5.1 to 5.6 m/s in about 2 to 3 ms, then moves up at 0.62 to 0.88 m/s.

- The soft 80° designs respond over 26 to 38 ms, so to them the landing is an
  impulse. The top is left moving down relative to the base, compresses the
  structure by 6 to 16 mm, and springs back.
- The stiff 40° designs compress by at most 1.9 mm and move with the carriage.
  Their tip peaks at the same moment as the carriage, 0.13 m/s faster on
  average (round 6).

**"The block may be imparting work."** Right, and measured: the carriage
rebounds at 0.62 to 0.88 m/s. It supplies 92 % of the stiff designs' COM peak
and 27 % of the soft designs'. Justin's point that the block's work
overshadows the result holds for the stiff designs. It does not hold for the
soft ones, whose rebound is mostly their own spring-back.

**"e greater than 1."** This part does not hold:

- e_tip is at most 0.39 in every one of the 81 filmed drops (specimen means
  0.143 to 0.387), and e_COM at most 0.23.
- Most of the energy of the drop is the carriage's. It goes into the mat: the
  carriage keeps 2 to 4 % of its kinetic energy. The specimen can take energy
  from the carriage only through the push at its bottom joints, while the
  carriage moves up.
- The bottom joints stop with the carriage, so their kinetic energy also goes
  to the carriage and the mat. It is never stored in the structure. What the
  structure stores comes from the part that keeps moving (the top), and it
  goes back to that same part, minus damping. So there is no transfer of the
  whole drop's energy into a smaller mass.
- Even a perfectly elastic specimen that behaves like a mass on a spring
  could leave at most at v_i + 2·v_carriage (the stacked-ball limit), which is
  e = 1.27 to 1.39 with the measured carriage peaks. The soft designs return
  a quarter of the relative speed, not all of it.

**"Can it still rank the best energy absorber within a family?"** Only if
"energy absorber" means "returns less speed", and with this caveat: on this
rig a low ratio is mostly a sign of stiffness.

- Any of the ratios (tip, COM, relative) measures how much speed comes back,
  that is, elastic return. Low rebound is a reasonable thing to want (a
  second impact can damage a payload), but it is not the same as absorbing
  energy.
- A stiff specimen barely deforms. It decelerates with the carriage, the mat
  absorbs the impact, and the specimen rides back up. Its ratio is the
  carriage's, the lowest any specimen gets, while it passes the shock
  straight through (T180 0.98 to 1.09, and 1.25 for drran7).
- A soft specimen takes the impact itself: it isolates the top (T180 0.80 to
  0.95), dissipates most of its relative kinetic energy, and gives back the
  rest as spring-back. "Flexes more" does not mean "absorbs more": flexing
  stores energy, and only damping removes it.
- So minimizing m·e² pushes toward stiff designs and minimizing T180 toward
  soft ones. The two objectives conflict through stiffness, which is why
  they are anti-correlated (ρ = −0.65 to −0.72 depending on the ratio).
- Within the 40° family, the tip ratio does not follow the carriage
  (r = −0.06 against e_carriage), so it does reflect the specimens, but its
  spread is small (SD 0.033 between specimens).
- The mass factor hardly matters: m spans 19.24 to 20.58 g, so the ranking by
  m·e² is essentially the ranking by e.

## 4. The integrated accelerometer for the optimizer

![](figures/28_integral_tip_com_relative_vs_video.png)

*Figure 28: (a) CH4 integral, first peak (round 6, reading c); (b) COM from
the mean of the CH4 and CH5 integrals; (c) CH4 minus CH5, against the
matching video quantity.*

**(a) The tip, as Justin reported.** Pearson r = 0.88, Spearman ρ = 0.79,
+0.34 ± 0.15 m/s high. What lies behind the 0.88:

- **It is inflated by the two groups.** The four 80° designs are far above the
  rest on both axes. Within the 40° designs, r = 0.73 and ρ = 0.67, and the
  integral puts 75 % of the pairs of specimens in the same order as the video
  (Kendall τ = 0.49).
- **Its error is as large as the differences it has to resolve.** Within the
  40° designs the integral scatters about the video by 0.13 m/s (SD), and the
  video peaks themselves differ by 0.15 m/s (SD).
- **"Consistent" is drop to drop, not specimen to specimen.** Over 20 drops the
  integral repeats to a median SD of 0.031 m/s (standard error of the mean
  about 0.007 m/s). Its specimen-level error against the video, 0.13 to
  0.15 m/s, is about 20 times larger, and more drops do not reduce it. A
  noise model built from the drop-to-drop scatter would trust the integral
  far more than it deserves.
- **The offset is not one number:** +0.36 m/s on the 40° designs and +0.22 m/s
  on the 80° designs. One correction factor would not turn it into a
  velocity.
- **The initial velocity matters less than it seemed.** With one initial
  velocity for all 27 (4.62 m/s, the mean), the agreement is unchanged:
  ρ = 0.83 overall and 0.73 within the 40° designs. For ranking alone, any
  value that is the same for every specimen gives the same order.
- **Against the alternative, it is a clear improvement.** The ballistic ratio
  used for batches 2 to 4 ranks the specimens like the video with ρ = 0.37 to
  0.42 (round 6). The integral's ratio: ρ = 0.81.

**(c) The tip relative to the carriage, CH4 − CH5.** It needs no initial
velocity, since gravity and the starting velocity cancel. Pearson r = 0.94
against the video's relative peak, ρ = 0.71; within the 40° designs ρ = 0.54.
It is +0.37 ± 0.15 m/s high, the same overshoot as (a). CH5 reproduces the
carriage's peak to −0.06 ± 0.12 m/s, so the overshoot is in CH4 itself.

**(b) The COM from the mean of CH4 and CH5 (Justin's 2026-09-22 suggestion)
does not work with these records** (r = −0.01). On the 80° designs its first
peak is the carriage's early one, and any later reading is swamped by CH4's
drift.

**The drift.** Between 80 and 100 ms of the record everything is close to
rest, but the CH4 integral reads +2.50 ± 0.42 m/s there and the CH5 integral
−0.75 ± 0.27 m/s. That is an average offset of +2.9 G and −0.9 G after the
shock. Removing a constant offset that brings both to zero over-corrects the
80° designs by about −0.6 m/s, so the offset is not constant and this is not a
clean fix.

**My view.** For the optimizer, the integral's first peak can serve as a
coarse ranking variable for rebound:

- it is far better than the ballistic ratio the campaign used;
- it exists for all 20 drops of every specimen, including the batches
  without video;
- it should be reported as an index, not a velocity;
- its specimen-level error (about 0.13 m/s) belongs in the noise model.

The larger problem is not the integration but what is being integrated:
section 3. A more accurate integral of the tip's peak would still rank
specimens mostly by stiffness.

## 5. Suggestions

- If the paper keeps a rebound objective, define it on the COM, or on the tip
  relative to the carriage. Call it a rebound index, and state that on this
  rig a stiff specimen scores low because the mat absorbs the impact.
- For energy absorbed by the specimen itself, the direct test is the classic
  one: drop the specimen alone onto a rigid plate, film it, and take the COM
  velocity before and after. That is the "object colliding with the floor and
  rebounding" that the index was meant to model, with no carriage or mat.
- If the integral feeds the optimizer: use the same reading for every
  specimen (first peak, 3.1 ms mean), one initial velocity for all, and the
  specimen-level error rather than the drop-to-drop SD in the noise model.

## Caveats

- The COM velocity assumes the three top joints move vertically like the
  tracked one and that the bottom joints stay on the carriage. The bottom
  joints were not tracked.
- W = 0.5 assumes the accelerometer, its housing and its cable are a small
  part of the mass. W = 0.4 or 0.6 changes the T180 correlation by at most
  0.07.
- The comparisons are per specimen: the video covers 3 filmed drops, the
  integrals drops 1 to 20.

## Files

- [`round7_center_of_mass.py`](round7_center_of_mass.py): everything in this
  round.
- [`results/round7_table.md`](results/round7_table.md): per-specimen table.
- [`results/round7_specimen_summary.csv`](results/round7_specimen_summary.csv),
  [`results/round7_com_per_clip.csv`](results/round7_com_per_clip.csv),
  [`results/round7_integral_per_drop.csv`](results/round7_integral_per_drop.csv),
  [`results/round7_stats.json`](results/round7_stats.json).
- Figures 26 to 28.

Usage: `python fetch_waveforms.py --raw /tmp/drop-raw --batches corny drran 2dran`,
then `python round7_center_of_mass.py`.
