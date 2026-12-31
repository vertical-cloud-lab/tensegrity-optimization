# Violet items and their fallbacks (not applied)

Written on 2026-12-31 for the JMI submission planned for 5 to 6 pm Mountain
Standard Time that day. Each item below is violet in the files because a
named author still has to supply or confirm it. If no answer comes by
4 pm Mountain Standard Time (23:00 UTC), use the fallback: each one is a
true statement that leaves the detail out or says that it was not recorded.
None of the fallbacks has been applied. Items 1 to 3, 6, 8 to 15, 18 and
19 have since been answered and are kept, marked resolved, so that the
numbers stay the same.
After applying any of the fallbacks, rebuild
as in [`../README.md`](../README.md) and check that no violet text is left
in the files that go to the journal (`grep -n 'confirm{' ../manuscript.tex
../supplementary.tex`; `toconfirm` in `cover-letter.md`).

## Manuscript (`../manuscript.tex`; the Word and ChemRxiv copies follow it)

| # | Where | Who | Violet now | Fallback |
|---|---|---|---|---|
| 1 | Section 2.1, design parameterization | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31), in his words: "We chose PLA and TPU because the two adhere well to each other, TPU 85A rather than the harder 90A and 95A grades for its material properties, and PLA because it is light and inexpensive to use and to prototype with." The unconfirmed draft reason (the same joint and print process for every specimen) is gone. |
| 2 | Section 2.2, fabrication | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31): the TPU printed through 0.6 mm nozzles before and after the High Flow kit, as every archived slicer project records. Audrey confirmed it on PR #151 (comment 8268174079, 2026-12-31): "The nozzle before we switched to the 0.6mm TPU high flow nozzle was just a regular 0.6mm nozzle." "The standard TPU nozzle it replaced was also 0.6 mm." is plain text. |
| 3 | Section 2.3, drop tests | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31): the cable was draped over a lever box on the wall for consistent slack, not tied off. Now: "The top sensor's cable was not tied off: it ran up from the specimen and over a lever box on the wall, which kept its slack consistent, to the recorder." |
| 4 | Authors' contributions, note | Justin, Audrey | "[Draft from the project record; the roles in violet are for Bal J and Christiansen AK to confirm; ...]" | Delete the note. (Jinkwan confirmed his roles on PR #151, comment 8266441126, 2026-12-31, so the note no longer names him.) |
| 5 | Authors' contributions, roles | Justin (Bal J) and Audrey (Validation) | the names in violet | Keep the roles of Bal J and Christiansen AK in black: each is backed by their own posts or Marcus's account in [`credit-draft.md`](credit-draft.md), and each author approves the paper with the submission. (Already in black: Han J under Validation, which Jinkwan confirmed on PR #151, comment 8266441126, 2026-12-31; and Funding acquisition, Hill JR and Baird SG, from Sterling on PR #151, 2026-12-31.) |
| 6 | Financial support | resolved | none | Resolved by Sterling on PR #151 (2026-12-31): "This work was supported by a Brigham Young University Mentored Research Grant awarded to J. R. Hill and S. G. Baird." The award notice gives no award number, so the placeholder is gone. |
| 7 | Financial support | Jeff or Sterling | "The funder had no role in the design of the study, ... [Jeff or Sterling: confirm.]" | Delete the sentence. JMI asks for the funder's role (author instructions, section 2.3.3.5), so Sterling can confirm it himself at submission instead. |

## Supplementary Materials (`../supplementary.tex`)

| # | Where | Who | Violet now | Fallback |
|---|---|---|---|---|
| 8 | Supplementary Note 5, printing | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31), as item 2: "Before the change the TPU printed through a standard 0.6 mm nozzle." |
| 9 | Supplementary Table 2, nozzle row | resolved | none | Resolved, as item 2: "0.6 mm standard, then 0.6 mm HF" in black. |
| 10 | Supplementary Table 2, TPU temperature | resolved | none | Resolved by Audrey on PR #151 (comment 8268174079, 2026-12-31): while printing she narrowed the TPU temperature range from its wider default and printed at 235 to 240 °C. The seed and batch-2 slicer projects record exactly that (preset range 235 to 240 °C, where the stock preset has 200 to 250 °C; 240 °C, and 235 °C on the first layer, as footnote b says). "240" is plain text. |
| 11 | Supplementary Table 2, footnote a | resolved | none | Resolved, as item 2: "standard 0.6 mm nozzle until the clog". |
| 12 | Supplementary Table 3 caption | resolved | none | Resolved, as item 2: "the standard 0.6 mm TPU nozzle, before the change". |
| 13 | Supplementary Note 7, sensor mounting | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31), as item 3: "In the campaign the top sensor's cable was not tied off: it ran up from the specimen and over a lever box on the wall, which kept its slack consistent, to the recorder. Run notes from drop tests before the campaign describe it as tied off to an iron rod instead." (`data/drop-tests/drift-calibration2/README.md` at commit f6471ad.) |

## Cover letter (`cover-letter.md`)

| # | Who | Violet now | Fallback |
|---|---|---|---|
| 14 | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31), who gave the date and paper number, and by a check of the proceedings: "An extended abstract of early campaign results (IDETC2026-196415) was presented on 25 August 2026 at the ASME IDETC-CIE 2026 conference in Houston, Texas, USA; it was a presentation-only submission and is not in the conference proceedings." The conference ran 23 to 26 August 2026 at the Hilton Americas-Houston. Its proceedings are published (the Design Automation Conference is Volumes 3A and 3B), but Crossref has no record with this number or title and doi:10.1115/DETC2026-196415 does not resolve. |

## Submission form (`submission-form.md`; typed into the journal's system, not uploaded)

| # | Who | Open now | Fallback |
|---|---|---|---|
| 15 | resolved | e-mail and ORCID iD | Resolved by Audrey on PR #151 (comment 8268174079, 2026-12-31): yerdua95@byu.edu and ORCID 0009-0000-3334-5441 (check digit valid), now in row 2 of the form, the ChemRxiv guide, the Word front page and `CITATION.cff`. |
| 16 | Justin | e-mail and ORCID iD | His BYU e-mail, which Sterling has; leave the ORCID field empty if the system allows it. |
| 17 | Jeff | ORCID iD 0000-0001-8427-0494, taken from his public ORCID record | Leave the field empty if the system allows it, or use the public record, which carries his name and his 2026 paper in *Machines*. |
| 18 | resolved | Conference line (IDETC-CIE 2026) | Resolved, as item 14: the form gives the paper number, place and dates. |
| 19 | resolved | award number | Resolved, as item 6: the award notice gives no award number, so leave any award-number field empty. The funder is Brigham Young University (Crossref Funder ID 10.13039/100006756). |
| 20 | Jeff or Sterling | funder's role | As fallback 7. |
| 21 | Justin | whether he met F. A. Santos or J. E. Florez-Coronel | Delete the bracket. The note already says "student authors of this work", which is true either way. |

The ChemRxiv guide (`../chemrxiv/CHEMRXIV-SUBMISSION.md`) has the same
open fields (Justin's row) and a Journal field
to fill once the paper is submitted. ChemRxiv waits until arXiv confirms
the withdrawal, so it is not part of the 2026-12-31 submission.

## Not violet: for Sterling to decide

| # | What | Text, if wanted |
|---|---|---|
| 22 | Acknowledgments (removed on 2026-12-31, when no one outside the author list was named). Marcus on PR #151 (comment 8265194247) describes a graduate student who was consulted briefly a couple of times on Bayesian optimization, explaining it to Marcus, Audrey and Jinkwan, and on data analysis; he leaves any further involvement to Sterling. JMI asks that each person acknowledged agree to be named. | If Sterling names him, with his consent, add before `\subsection*{Authors' contributions}` in `../manuscript.tex`: `\subsection*{Acknowledgments}` and "The authors thank [name] for explaining Bayesian optimization to the student authors and for advice on data analysis." Then rebuild the manuscript, the Word copy and the ChemRxiv copy. Otherwise leave the section out, as now. |
