# Reviewer read of the JMI PDFs (2026-12-29)

An independent agent read `manuscript.pdf` and `supplementary.pdf` page by
page as a JMI reviewer would. It reviewed the build of commit 2a61b1c, and
it did not see the source. This file records every finding and what was done
about it. Commits 22a33a0 and ec0d7e5 made the fixes and rebuilt both PDFs,
the Word copy and the submission package. Page numbers below are pages of the
reviewed build; the rebuilt manuscript is 34 pages and the SI 27.

Status: **fixed** (changed and rebuilt), **partly** (some of it changed, the
rest is noted), or **authors** (needs knowledge or a decision only the authors
have; listed again at the end).

## Must fix before submission

| ID | Finding | Status |
| --- | --- | --- |
| M1 | Leave-one-group-out paragraph said holding out a high value *raises* the mean of the rest. | fixed: "lowers the mean of the rest, so the prediction moves opposite to the held-out value" |
| M2 | Abstract, objective definition and Fig. 4 caption said the campaign optimized $I_{reb}$; it optimized $E_{reb}$. | fixed: the optimizer minimized $E_{reb}$, the paper reports $I_{reb}$ (adopted after batch 4), and the two order the designs almost identically |
| M3 | Conclusions said the model steered batch 4 to the wide corner; Results say five of nine prints went to the tall corner and amplified. | fixed in Conclusions and in the surrogate-audit paragraph: the batch was split, the wide family gave all four attenuators, the tall corner gave five amplifiers |
| M4 | Specimen counts (54 + 9 = 63; corny7, corny8, corny2 also tested more than once); CV and mass statistics did not state their scope. | fixed: 63 tested specimens (54 campaign plus 9 copies), each statistic names its set (copies reach 4.5% CV) |
| M5 | Nine conference references printed without titles; ref. 48 pages. | fixed: the chem-acs proceedings driver is patched to print the title; PMLR entry corrected to 21:1 to 21:25 |
| M6 | Ref. 58 garbled ("Chen, W. (;"). | fixed: author list corrected in `tools/new-refs.bib` |
| M7 | An en dash in ref. 3 (bib fixed, PDF not rebuilt). | fixed: rebuilt; no U+2013 or U+2014 in either PDF or the Word copy; `make_bib.awk` rewrites Unicode dashes in titles |

## Should fix

| ID | Finding | Status |
| --- | --- | --- |
| S1 | Fig. 2(b) shows corny7 at 0.803 without its copies; uses $E_{reb}$ before it is defined. | fixed in the caption |
| S2 | Fig. 5 and SI Figs. 5 and 6 label the $E_{reb}$ axis "mass-weighted rebound". | partly: the Fig. 5 caption now says the axis title means $E_{reb}$, and the SI already says so; the plotted axis titles are unchanged |
| S3 | "The three corny2 copies, the only ones on healthy seats" (copy 2 fails the gauge). | fixed: "two of which pass the seat gauge" |
| S4 | "Supports a corny7 transmissibility near 0.90" overreaches. | fixed: "consistent with about 0.90 to 0.94 ... they do not fix it more closely" |
| S5 | Ranking check quoted only the favorable copy readings. | fixed: adds $\rho = 0.77$ ($p = 0.021$) at 0.940 |
| S6 | Copy range stated two ways (0.90 to 0.97 and 0.09 to 0.14 below). | fixed: session means 0.91 to 0.97 everywhere (paper, graphical abstract, cover letter, form, summary); the 0.09 to 0.14 sentence names the design-level readings |
| S7 | $\rho = -0.59$ and $-0.65$/$-0.72$ for one relation. | fixed: $-0.59$ is named as the first video analysis. 2026-12-30: that analysis followed the wrong vertex and is no longer quoted; the paper gives $-0.65$ ($p = 0.0002$) from the corrected tracking and says that four designs carry most of it |
| S8 | "Ranks specimens similarly to the measured rebound" overstates. | fixed: "only loosely ($\rho = 0.52$)". 2026-12-30: with the corrected tracking the ballistic fraction does not clearly rank the specimens like the video ($\rho = 0.37$, $p = 0.055$), and the paper says so |
| S9 | Prior self-driving labs described as having no person in the loop. | fixed: "without a person in each cycle" |
| S10 | Conclusions quoted the learned-noise surrogate's sensitivities as if they chose the batches. | fixed: removed |
| S11 | "The family the acquisition had favored since batch 2" is unsupported. | fixed: removed |
| S12 | Fig. 3 is a pre-campaign felt-stack drop, not a campaign drop. | no change: the caption already says so; a campaign drop would need a new capture from the archive (authors) |
| S13 | 0.940 is the mean of three copy session means, not of all valid drops (drop-weighted: 0.918). | fixed in Table 4 (hypervolume), the copies table caption and `results-check/README.md` |
| S14 | SI Table 6 caption's warm-up rule contradicts its two-drop corny7 sessions. | authors |
| S15 | Table 4 cited before Table 3. | fixed: tables now numbered in order of first citation |
| S16 | SI items cited out of order; several never cited. | partly: the closing note no longer says every SI item is cited; reordering the SI is left for the next pass |
| S17 | SI Fig. 1 labels (bore, captive head, ...) do not match its caption; Design F not shown. | partly: Madsen confirmed (PR #76, 2026-12-29) that every specimen used the captive-core joint, a TPU ball held in the PLA strut end, and the paper and SI now say so; the labels and whether to show Design F are left for the authors |
| S18 | Specimen and sensor mounting, and sensor mass, are not described. | partly: Methods and SI now name both sensors with rated range and mass (base PCB 350C04, 5.4 g; top Dytran 3133A4, about 1 g) and give the pocket, the wax and the tape around it (Madsen, PR #76, 2026-12-31) and the base sensor held with wax and taped over (Madsen, PR #151, 2026-12-31); the top sensor's cable was draped over a lever box on the wall for consistent slack, not tied off (Madsen, PR #151, 2026-12-31; the run notes before the campaign tied it to an iron rod). Specimen hold-down answered by Madsen (PR #76, 2026-12-31): three elastic cords from the bottom vertices to the bolts of the acrylic base plate, now in Methods and the SI; Limitations add that the cords, which wrap the bottom vertices and the lower tendons, may add scatter, and Methods and the SI say that the cord tension was not measured (Madsen, PR #151, 2026-12-31) |
| S19 | Energy-absorption framing (Introduction sentence, Section 1.1 title, keyword). | fixed: "shock attenuation" keyword, retitled section, reworded sentence |
| S20 | "Pre-registered" for an agent task with no registry. | fixed: "prespecified" in the paper, SI and `data-and-code/coverage.md` |
| S21 | Gauge timeline (defined 2026-09-12; batch 4 printed 2026-09-11) and why corny1 (1.24) and corny3 (1.17) were not re-seated. | partly: the paper now gives the batch-4 test dates (2026-09-12 and 2026-09-14, from the recorder headers) and the gauge timeline (introduced 2026-09-12; the 2026-09-15 check-in flagged corny1 and corny3 and asked for six re-seats, none run). Why: Madsen (PR #76, 2026-12-31) says the re-seats were planned but tower use was halted before they could be run; the paper now says so |
| S22 | Trials 40 and 44 share one geometry (infill 18 vs 19%); tall designs sit at box bounds. | fixed: checked against `manuscript/data/t3-prism-bo-round4-predictions.csv` and disclosed in the batch-4 paragraph ($I_{reb}$ 15.6 vs 4.1 mg) |
| S23 | Input counts 5, 6 and 12. | no change: the batch-2 fit used 5 geometry inputs and later fits added weighed mass (6); authors to confirm what "6 to 12" counts |
| S24 | 93% simulation result without its caveat. | fixed: the contributions list now gives the control-pair result |
| S25 | SI "no ratio exceeds 0.39" is undefined. | fixed 2026-12-30: "no filmed drop returns more than 0.39 of its arrival speed" |
| S26 | Replicate plan endpoints E1 to E4 cited but not included. | authors |
| S27 | "This version" wording implies an undisclosed earlier version. | fixed: "since the preprint"; the cover letter discloses the arXiv submission. 2026-12-30: the arXiv submission was never announced and its withdrawal was requested, so the AI statement now says "the text revisions made in December 2026" and the cover letter says the authors plan to post a preprint on ChemRxiv |
| S28 | Acknowledgments name no one and sit outside Declarations. | partly: moved into Declarations; names are an author decision (marked in violet) |
| S29 | Four sentences that sell rather than inform. | fixed: all four rewritten |
| S30 | Repetition of the stiffness and corny7 caveats; Section 2.6 repeats the AI statement. | authors (a cut the authors should make, since each caveat sits where a reader may land) |

## Minor

Fixed: 1 (heading hyphenation), 2 (SI title break), 3 (caption path removed,
qNEHVI defined at first use), 4 (Ye et al. cited), 5, 6 (percent without a
space in PDF and Word), 7, 8 (spread given as two print-to-print standard
deviations), 9 (reference now points to Section 2.1), 10 (p. 7), 11, 12, 13,
15, 21 (G defined; inch units remain), 22 (commit 4e4c0c2 cited; since 2026-12-30 the corrected tracking, dff8299), 24 in part
(labels "1.", "Fash. Text."), 25.

Left: 3 (Fig. 1 label overlap and 5 pt labels), 10 (p. 24), 14 (corny2 copies
quoted in $E_{reb}$), 16 (walking-aid tips, part of the authors' plan), 17
(Limitations is one long paragraph), 18 to 20 and 23 (SI tables and draft
wording that needs the authors), 24 (missing DOIs for refs. 6, 7, 10; spacing
in some DOIs; "2nd ed."), 26 and 27 (Figs. 4 and 5 come from the November 2026
figure scripts), 28 to 31 (layout; JMI typesets accepted papers), 32 (keyword
"mechanical metamaterials" kept: the paper calls the prism a candidate unit
cell).

## For the authors

Each answerable in a line or two; the reviewer would likely ask most of them.

1. How are the specimen and the top accelerometer mounted, and what is the
   sensor's mass on a cell of about 20 g? (S18) *Mostly answered: three
   elastic cords tied the bottom vertices to the plate bolts (Madsen,
   2026-12-31), and the run notes and data sheets give the sensor mounting
   (about 1 g, waxed in a printed pocket with the entrance taped, cable tied
   off). Madsen confirmed the top sensor's wax and tape and gave the base
   sensor's mounting, wax with tape over it (PR #151, 2026-12-31). Answered:
   in the campaign the cable was draped over a lever box on the wall, which
   kept its slack consistent, and was not tied off (Madsen, PR #151,
   2026-12-31, comment 8265194247).*
2. Is the 0.953 cross-calibration applied to $t_{180}$, and in which direction?
   Five of the ten attenuators lie between 0.953 and 1.0.
3. Why were corny7 and the gauge-failing batch-4 sessions (corny1 1.24, corny3
   1.17) never re-seated, and on which dates was batch 4 tested? (S21) *Dates
   answered from the recorder headers (2026-09-12 and 2026-09-14). Answered
   by Madsen (2026-12-31): the re-seats were planned, but tower use was
   halted before they could be run (on 2026-10-19, when the base
   accelerometer broke; Madsen on issue #115).*
4. SI Table 6: are the two-drop corny7 copy sessions warm-up drops under the
   paper's own rule, and how were they scored? (S14)
5. SI Fig. 1: which labels are right, the figure's or the caption's, and should
   Design F be shown? (S17) *Madsen confirmed that every specimen used Design
   F; the labels are still open.*
6. What does "no ratio exceeds 0.39" (SI p. 13) measure? (S25)
7. Should the replicate plan (endpoints E1 to E4) go into the SI? (S26)
8. Who should the Acknowledgments name? (S28) *Settled by Baird
   (2026-12-31): no one outside the author list is named, so the section is
   removed.*
9. Is the batch-4 ranking more than a two-cluster effect? Within the tall
   family $\rho = -0.10$ ($n = 5$).
10. Would the learned-noise model have chosen different batches, and do the box
    bounds limit the search?
11. How sensitive are the fronts to the 15 to 70 ms rebound window?
12. Could PLA color, the 0.6 g mass difference or session order explain why the
    corny7 copies read higher?
13. Were as-printed cable diameters measured on the attenuators, and what shows
    the specimens stay elastic?
14. Is amdjwm Sobol spec 03 or spec 06?
