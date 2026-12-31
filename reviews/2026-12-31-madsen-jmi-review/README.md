# Marcus Madsen's review of the JMI draft (2026-12-31)

Source: the Word file Marcus attached to his
[PR #76 comment of 2026-12-31](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-8244319403).
It has 15 comments, all his, written on 2026-12-30, and no tracked changes. The
file is the draft of 2026-12-29 (it still reads "no better than the best seed
specimen (0.893)"), so each comment was matched to the current text before
anything was changed. Where a comment conflicts with a later decision, the
later decision stands and the conflict is noted below.

The edits are on the branch `claude/jmi-madsen-review-20261231`
([PR #152](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/152)),
stacked on PR #151. Links below point to commit `50d6402`.

## 1. Answers to the questions in the comment

**Top sensor and cord tension.** Both answers are now plain text in
[Methods 2.3](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L681-L686)
and in Supplementary Note 7: "We secured the top sensor (about 1 g) by placing
wax inside one pocket, pressing the sensor in against the wax, and wrapping
tape around the outside of the pocket in the same way each time." and "We did
not record the cord tension."

**Violet drafts still open.** Violet text (the `\confirm{...}` macro) marks a
sentence drafted from the record that an author still has to confirm.

| Where | What it says | Who |
|---|---|---|
| [Methods 2.3, L684](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L684-L686) and [Supplementary Note 7, L622](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/supplementary.tex#L620-L625) | The sensor's cable was tied off to the fixture and the base sensor was taped to the base plate (from the run notes). The "about 1 g" sensor mass also comes from the run notes. | Marcus |
| [Methods 2.1, L497](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L497-L503) | New, for comment 17: why the material pair is not a design variable. | Marcus (or Sterling) |
| [Methods 2.2, L643](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L643-L645), [SI L330](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/supplementary.tex#L330-L332), [SI L360-L361](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/supplementary.tex#L360-L361), [SI L375](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/supplementary.tex#L375), [SI L437](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/supplementary.tex#L437) | The standard TPU nozzle before the High Flow kit was also 0.6 mm, and the TPU printed at 240 °C. | Audrey |
| [CRediT, L1861-L1874](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L1861-L1874) | Author roles, including Justin's and the Validation roles. | Every author |
| [AI statement, L1971](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L1971-L1972) | The human authors have reviewed the manuscript in full. | Every author |
| [Funding, L1976](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L1976) | Mentored Research Grant award number. | Jeff |

**"Extended abstract" and "proceedings".** The open question was whether the
IDETC 2026 extended abstract is in the proceedings.

- The *extended abstract* is the two-page conference submission in
  [`idetc-abstract.tex`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/idetc-abstract.tex)
  ("Extended Abstract, ASME IDETC-CIE 2026, Track DAC-10"), last edited on
  2026-04-20. It is shorter than a full conference paper and usually gets a
  lighter review.
- The *proceedings* are the published, citable record of a conference. For
  ASME IDETC-CIE they are volumes in the ASME Digital Collection, where each
  paper has a paper number (DETC2026-xxxxx) and a DOI. Abstracts and
  presentation-only submissions are often left out of the proceedings.
- Why it matters: JMI asks authors to disclose prior publication. If the
  abstract has a DOI or paper number, the cover letter should cite it and say
  what is new. If it was only presented (a talk or a poster), the one-line
  mention in the cover letter is enough. If it was never presented, that line
  should be deleted. The line is the violet "Keep or delete" sentence in
  [`cover-letter.md` L60-L62](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/submission/cover-letter.md#L60-L62),
  and the same question is in
  [`submission-form.md` L84-L86](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/submission/submission-form.md#L84-L86).
  Your ASME author account or the acceptance e-mail will say which case
  applies.

## 2. The 15 comments, one by one

Numbers are the comment ids in the Word file.

| # | Anchor in the 2026-12-29 draft | Comment (short) | Response |
|---|---|---|---|
| 1 | Abstract | Accurate, but too much information; reads like a travelogue; should be more results-focused. | Main text trimmed: dates, fault detail and the felt aside are out (comments 27, 62, 63). The abstract itself was left alone, because Sterling asked the PR #151 session of 2026-12-31 for proposals on the abstract and conclusions, and editing it here would collide with that. Your comment should feed those proposals. |
| 2 | "Tensegrity" (abstract start) | The ballistic model is the weakest point, and integration may change the rankings. Explain why the ballistic model was used and that integration would be better in future. | Done. Methods now explains the choice: a contact time does not depend on the sensor's scale or baseline, while an integral through an impact of several hundred G accumulates both errors ([L762-L767](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L762-L767)). Path Forward names integration as the next measure, with what it still needs ([L1721-L1726](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L1721-L1726)). PR #151 added the integration re-analysis as Supplementary Note 17. It does change the rankings: it keeps only corny7 and drran5 of the five final front members, and the hypervolume gain becomes about 13% instead of 56%. |
| 4 | "but it lets the campaign use a dual-material printer and a drop tower that are not automated" | Wording odd; suggested replacement. | Done, close to your wording: "That slows each cycle, one nine-specimen plate at a time, but a dual-material printer and a drop tower help to speed the testing process." |
| 5 | "The mass-weighted rebound index ... grows with ... a timing-based index" | For review: use integrated velocities, with or without a correction factor; the video shows the ballistic model is inaccurate. | Not switched. The campaign optimized the timing index, so the paper reports on it; changing the reported objective now would change every ranking and needs Sterling's decision. The integrated measure is reported as a re-analysis (Supplementary Note 17) and recommended in Path Forward: "Before it replaces that index it needs the arrival speed measured on every drop rather than assumed, a bound on the drift of the integral, and a check against video of whether a correction factor is needed." |
| 7 | "The optimizer that chose batches 2 to 4 used the rebound index's first-power form." | Needs justification; e² was chosen because it is closer to the rebound-energy derivation. | Done. Contributions and Methods now say why: returned kinetic energy scales with the square of a velocity ratio, so squaring weights rebound the way an energy-based score would. This matches your recollection. |
| 8 | Contribution on the high-speed video check | Discuss with Sterling making Justin a contributing author. | Already done: Sterling added Justin Bal as fourth author on PR #151 (2026-12-30). His roles are violet drafts for him to confirm. |
| 17 | "Design family and search-space evolution" | As a materials lab, we don't explain why material is not a variable. | Drafted in violet ([L497](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L497-L503)): the pair is fixed so the strut-end joint and the print process are the same for every specimen; from batch 3 the search varies how the two materials print, not the materials. Please confirm it or give the real reason. |
| 19 | "batch 2 17.91" | Add "weighed". | Done: "the batch-2 specimens weighed 17.91 to 23.47 g". |
| 27 | "unlike a felt stack" | Do we need to say we considered felt? | Removed from the fixture paragraph. Felt stays only in the Fig. 3 caption, because the drop plotted there landed on felt and the caption has to say so. Swapping in a campaign drop would remove it entirely, if you prefer. |
| 32 | "We adopted Ireb after the final batch ..." | Weak point: was the goal changed partway, and was the new method carried far enough? | Answered in section 3.4. Methods now says plainly that no printed batch was chosen with I_reb. |
| 37 | "Surrogate and noise model" | Least confident here; would like to review it. | Plain-language primer in section 3.2. |
| 41 | "2.5 Simulation-Only Campaign" | Pull up the data and context. | Section 3.1. |
| 50 | "amdjwm has no weighed mass" | Let's get it in; perhaps Jinkwan can weigh it. | Section 3.3 gives what a mass would change, and the paper now says it in one sentence in its Section 3.2, with the details in Supplementary Note 12. Added to the co-author summary as a request for Jinkwan. |
| 62 | "On 2026-09-28," | Reads like a lab log; the date is not relevant. | Done. Dates are gone from the main text except the two in Data Availability, which identify archived files. The dates the timeline needs (batch-4 testing, the 2026-09-15 check-in, the halt on 2026-10-19) moved to Supplementary Note 7. |
| 63 | Fault paragraph in the replicate study | Too much detail on breakage and halting; enough to say validation stopped because the equipment broke and will resume when the tower is approved. | Condensed to one paragraph that ends "We will test them as soon as the drop tower is approved for use again." It still reports the plate-1 copies and why they are read as indications, because Sterling asked on 2026-12-29 for the copies to be reported. The full record stays in Supplementary Note 11. |

## 3. Requested information

### 3.1 Simulation-only campaign (comment 41)

What it is: a campaign run entirely in a MuJoCo model of the drop tower (rigid
PLA struts, tension-only TPU tendons, impact contact calibrated once against
the reference prism). Printed mass is fixed at 20.23 g, the search varies four
shape ratios, and the two minimized objectives are t180 and envelope volume.
Each of ten seeds runs 45 designs (a nine-design Sobol batch, then four
batches of nine chosen by qNEHVI on Ax's default single-task GP), against
random, Sobol, Latin hypercube and compass-search baselines at the same budget.

Results ([Section 3.5](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L1557-L1590)):
BO reached 93.0% of a best-known reference hypervolume (seed range 90.0 to
96.1%), against 76.5 to 79.1% for the baselines, and beat every baseline on
all ten seeds (one-sided exact Mann-Whitney p = 5.4e-6, the smallest that ten
runs against ten allow). On the control pair (t180 with peak tendon strain),
BO reached 82.6% against 77.4 to 79.8%, and no comparison survives a
Bonferroni correction (smallest p = 0.018).

Caveats worth checking: the objective pair was chosen by a pre-stated screen
for the pair a random batch covers worst, so the result shows that the
optimizer finds a front that sampling misses when one exists; the simulated
struts are rigid, so t180 stays below about 1 and the amplification measured
on hardware is not reproduced; the surrogate is the default GP, not the
SAASBO model of the physical campaign.

Where to look:

- Methods [Section 2.5](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/manuscript.tex#L974-L995) and Supplementary Note 16 (simulator and scoring details).
- Data: [`manuscript/data/sim/`](https://github.com/vertical-cloud-lab/tensegrity-optimization/tree/50d6402/manuscript/data/sim) (per-seed results, the reference sweep, the screen of six objective pairs, audits).
- Tables: [`sim-campaign.tex`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/manuscript/tables/sim-campaign.tex) and [`si-sim-campaign.tex`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/manuscript/tables/si-sim-campaign.tex), generated by [`scripts/figures/sim_campaign_tables.py`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/scripts/figures/sim_campaign_tables.py) (`make sim`).
- Figures and provenance: [`figures/sim/README.md`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/figures/sim/README.md).
- History: the simulator came from [PR #33](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33), and the campaign as reported from [PR #123](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/123).

### 3.2 The surrogate and noise model in plain language (comment 37)

- **Surrogate.** The optimizer cannot afford to print every design, so it fits
  a statistical model, a Gaussian process (GP), to the specimens tested so
  far. For any untested design the GP gives a predicted value of each
  objective and an uncertainty, which is small near tested designs and large
  far from them.
- **Why SAASBO.** A GP has settings (length scales) that say how quickly each
  input changes the output. SAASBO starts from the assumption that only a few
  inputs matter, and instead of picking one best set of settings it averages
  over many plausible ones (the NUTS sampling in the paper). With as few
  specimens as this campaign has, that averaging tends to give more honest
  uncertainty. The paper does not claim that it beats a plain GP here.
- **Noise model.** Each specimen's value is a mean over its stabilized drops
  (99 or 101 for the seeds, 18 to 20 later), so it has a standard error. The
  model is told that error rather than asked to estimate it. For t180 it is
  the drop-to-drop spread divided by the square root of the number of drops.
  For I_reb it also includes a mass term (0.457 g, the spread over three
  prints of one seed design), because I_reb uses the weighed mass.
- **What that means.** The noise covers repeat drops of one specimen in one
  seating, not a fresh print of the same design. That is why the corny7
  copies can read 0.91 to 0.97 while the model treated corny7's 0.803 as
  precise. Section 3.4 of the paper measures what this cost in held-out skill.
- **Choosing the next batch.** qNEHVI scores a candidate batch of nine by how
  much it is expected to grow the hypervolume, given the model's predictions
  and uncertainty, and the optimizer recommends the best-scoring batch.

### 3.3 What weighing amdjwm would change (comment 50)

amdjwm's t180 is 0.9805 and its rebound fraction is 0.0296, so its I_reb would
be 0.877 mg per gram of mass. Across the seed batch's mass range (18.5 to
22.04 g) that is 16.2 to 19.3 mg, which would put it on the seed front in place
of 6nheas, which it dominates. Recomputed at the paper's reference (1.35, 50 mg):

| amdjwm mass | Seed HV | HV after batch 4 | Total gain | Without corny7 | Without corny7 and corny6 |
|---|---|---|---|---|---|
| none (as now) | 14.72 | 23.02 | 56.4% | 34.9% | 16.4% |
| 18.5 g | 15.50 | 23.02 | 48.6% | 28.1% | 11.7% |
| 20.23 g | 15.45 | 23.02 | 49.0% | 28.5% | 11.9% |
| 22.04 g | 15.40 | 23.02 | 49.5% | 28.9% | 12.1% |

The final front does not change, because corny6 (0.911, 7.5 mg) dominates
amdjwm at any plausible mass, but the seed front improves, so every reported
gain shrinks by about 7 points. Even with a mass, amdjwm cannot enter the
surrogate fit until its design is identified. Reviewer question 14 in
[`reviewer-read.md`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/50d6402/jmi/submission/reviewer-read.md)
asks whether it is Sobol spec 03 or 06 (both printed, neither with a drop
session), so measuring its height, radius and strut diameter when it is
weighed could settle that as well. Computed with awk from
`manuscript/data/t3-prism-bo-batch-drop-results.csv` and
`manuscript/tables/batch-results.tex`; the same calculation reproduces the
paper's 14.72, 23.02 and 19.85.

Rechecked later on 2026-12-31 for Sterling, with
`jmi/results-check/amdjwm.sh` (output `amdjwm.txt`), which adds amdjwm to the
data the paper's hypervolume code reads: the numbers hold. The 50% given here
earlier for 22.04 g was 49.5% rounded up, so the paper says "about 49%". On
the E_reb axis the gain becomes 56.6 to 58.9% instead of 64.7%.

### 3.4 Was the objective changed partway? (comment 32)

No printed batch was chosen with I_reb. All three model-recommended batches
(2 to 4) were chosen by minimizing E_reb = e_reb m g h, and I_reb was adopted
after batch 4 for reporting. The two rank the 35 specimens almost the same way
(Spearman 0.990; 21 of 595 pairs swap order). A fifth batch was generated
under I_reb but never printed, because drop testing stopped. The changes that
did happen mid-campaign were in batch 3: infill and four filament settings
joined the search, and the mass basis changed to printed mass. The paper
reports both.

## 4. List of suggestions and changes requested

- [x] Add the top-sensor mounting (wax, sensor, tape) and that cord tension was not recorded.
- [x] Reword the Introduction sentence on the printer and drop tower (comment 4).
- [x] Add "weighed" to the batch-2 mass range (comment 19).
- [x] Drop the felt aside (comment 27); kept only in the Fig. 3 caption, see above.
- [x] Justify the squared rebound fraction (comment 7).
- [x] Explain why the timing model was used and that integration is better for later campaigns (comment 2).
- [x] Say why materials are not a variable (comment 17), drafted in violet.
- [x] Remove lab-log dates (comment 62) and condense the fault paragraph (comment 63).
- [x] Make Justin an author (comment 8), done on PR #151.
- [x] Pull up the simulation-campaign data (comment 41), the surrogate primer (comment 37) and the objective history (comment 32).
- [ ] Make the abstract shorter and more results-focused (comment 1): left for the PR #151 abstract proposals rather than edited here.
- [ ] Switch the reported rebound measure to integrated velocities (comment 5): not done; for Sterling to decide, with Supplementary Note 17 as the evidence.
- [ ] Weigh amdjwm (comment 50): Jinkwan, next time he is on campus.
- [ ] Answer whether the IDETC extended abstract was presented and is in the proceedings.
- [ ] Confirm the two violet sensor-mounting details and the materials sentence.
