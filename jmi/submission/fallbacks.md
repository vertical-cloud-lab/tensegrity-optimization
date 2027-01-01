# Violet items and their fallbacks (applied after the 4 pm cutoff)

Written on 2026-12-31 for the JMI submission planned for 5 to 6 pm Mountain
Standard Time that day. Each item below is violet in the files because a
named author still has to supply or confirm it. If no answer comes by
4 pm Mountain Standard Time (23:00 UTC), use the fallback: each one is a
true statement that leaves the detail out or says that it was not recorded.
The cutoff passed, and on Sterling's request (PR #151, comment
8268308552) the fallbacks of items 4, 5, 16, 17 and 21 were applied; items
7 and 20 were resolved by Sterling instead. Items 1 to 3, 6, 8 to 15, 18
and 19 had been answered before. Every item is kept, marked applied or
resolved, so that the numbers stay the same. Item 23, the Acknowledgments,
was added after the cutoff and resolved by Sterling (PR #151, comment
8268907296), so no violet text is left. Justin gave his ORCID iD on
2027-01-01 (item 16).
After applying any of the fallbacks, rebuild
as in [`../README.md`](../README.md) and check that no violet text is left
in the files that go to the journal (`grep -n 'confirm{' ../manuscript.tex
../supplementary.tex`; `toconfirm` in `cover-letter.md`).

## Manuscript (`../manuscript.tex`; the Word and ChemRxiv copies follow it)

| # | Where | Who | Violet now | Fallback |
|---|---|---|---|---|
| 1 | Section 2.1, design parameterization | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31), in Marcus's words: "We chose PLA and TPU because the two adhere well to each other, TPU 85A rather than the harder 90A and 95A grades for its material properties, and PLA because it is light and inexpensive to use and to prototype with." The unconfirmed draft reason (the same joint and print process for every specimen) is gone. On 2027-01-01 Audrey corrected the adhesion clause (PR #151, comment 8269682733): PLA and TPU do not adhere well to each other. The paper no longer gives adhesion as a reason and says instead that the TPU cables meeting at a vertex are joined to one another and held by the PLA strut end. |
| 2 | Section 2.2, fabrication | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31): the TPU printed through 0.6 mm nozzles before and after the High Flow kit, as every archived slicer project records. Audrey confirmed it on PR #151 (comment 8268174079, 2026-12-31): "The nozzle before we switched to the 0.6mm TPU high flow nozzle was just a regular 0.6mm nozzle." "The standard TPU nozzle it replaced was also 0.6 mm." is plain text. On 2027-01-01 Audrey added (comment 8269682733) that both nozzles were 0.6 mm because the two nozzles of the dual extruder must match, and that full plates of nine could be printed only after the High Flow kit; the main text now says both, drops the clog, and dates the kit 2026-08-17 as Marcus's issue #96 post records. Sterling corrected the reason on 2027-01-01 (PR #151): the matching diameters were a limit of the slicer, not of the printer, because Bambu Studio 2.9.2 (2026-11-24) added mixed nozzle diameters on the H2D (byu-vcl issue 401), so the main text now says that the slicer versions we used required the same diameter on both extruders. |
| 3 | Section 2.3, drop tests | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31): the cable was draped over a lever box on the wall for consistent slack, not tied off. Now: "The top sensor's cable was not tied off: it ran up from the specimen and over a lever box on the wall, which kept its slack consistent, to the recorder." |
| 4 | Authors' contributions, note | applied | none | The draft note is deleted (fallback applied after the 4 pm cutoff on 2026-12-31). |
| 5 | Authors' contributions, roles | applied | none | The roles of Bal J and Christiansen AK are in black (fallback applied after the 4 pm cutoff on 2026-12-31): each is backed by their own posts or Marcus's account in [`credit-draft.md`](credit-draft.md). Han J's Validation role was confirmed by Jinkwan (PR #151, comment 8266441126), and Funding acquisition (Hill JR, Baird SG) by Sterling. |
| 6 | Financial support | resolved | none | Resolved by Sterling on PR #151 (2026-12-31): "This work was supported by a Brigham Young University Mentored Research Grant awarded to J. R. Hill and S. G. Baird." The award notice gives no award number, so the placeholder is gone. |
| 7 | Financial support | resolved | none | Resolved by Sterling on PR #151 (comment 8268308552, 2026-12-31): the funder had no role, and the Mentored Research Grant is the only funding. The sentence is plain text. |

## Supplementary Materials (`../supplementary.tex`)

| # | Where | Who | Violet now | Fallback |
|---|---|---|---|---|
| 8 | Supplementary Note 5, printing | resolved | none | Resolved by Marcus on PR #151 (comment 8265194247, 2026-12-31), as item 2: "Before the change the TPU printed through a standard 0.6 mm nozzle." |
| 9 | Supplementary Table 2, nozzle row | resolved | none | Resolved, as item 2: "0.6 mm standard, then 0.6 mm HF" in black. |
| 10 | Supplementary Table 2, TPU temperature | resolved | none | Resolved by Audrey on PR #151 (comment 8268174079, 2026-12-31): while printing she narrowed the TPU temperature range from its wider default and printed at 235 to 240 °C. The seed and batch-2 slicer projects record exactly that (preset range 235 to 240 °C, where the stock preset has 200 to 250 °C; 240 °C, and 235 °C on the first layer; footnote b now adds that the TPU starts only at layer 5 or 6, so that first-layer value never applies, byu-vcl issue 623). "240" is plain text. |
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
| 16 | e-mail applied; ORCID iD resolved | e-mail and ORCID iD | ORCID iD resolved by Justin on PR #151 (comment 8271219738, 2027-01-01), where he also approved the manuscript: 0009-0001-4300-1535 (check digit valid; the public ORCID record carries his name and Brigham Young University), now in row 4 of the form, the ChemRxiv guide, the Word front page and `CITATION.cff`. E-mail, applied after the cutoff: the form and the ChemRxiv guide give his BYU e-mail, which Sterling has. The Word copy's front page (`../tools/docx-front.tex`) leaves out his e-mail instead of printing "[to add]" (applied on PR #151, comment 8268907296): the repository does not hold his address, so type it into the system's author fields, or add it to the front page's list of e-mail addresses before uploading. |
| 17 | applied | ORCID iD 0000-0001-8427-0494, taken from his public ORCID record | Applied after the cutoff: the form gives the iD as his public record does (it carries his name and his 2026 paper in *Machines*, and Crossref gives the same iD); Jeff has not confirmed it in this repository. Leave the field empty instead if Sterling prefers. |
| 18 | resolved | Conference line (IDETC-CIE 2026) | Resolved, as item 14: the form gives the paper number, place and dates. |
| 19 | resolved | award number | Resolved, as item 6: the award notice gives no award number, so leave any award-number field empty. The funder is Brigham Young University (Crossref Funder ID 10.13039/100006756). |
| 20 | resolved | funder's role | Resolved, as item 7. |
| 21 | applied | whether he met F. A. Santos or J. E. Florez-Coronel | Applied after the cutoff: the bracket is deleted. The note says "student authors of this work", which is true either way. |

The ChemRxiv guide (`../chemrxiv/CHEMRXIV-SUBMISSION.md`) has the same
open field (Justin's e-mail) and a Journal field
to fill once the paper is submitted. ChemRxiv waits until arXiv confirms
the withdrawal, so it is not part of the 2026-12-31 submission.

## Not violet: for Sterling to decide

| # | What | Text, if wanted |
|---|---|---|
| 22 | Acknowledgments | Resolved by Sterling on PR #151 (comment 8268308552, 2026-12-31): thank Xavier Zaitzeff if he is the graduate student Marcus describes. See item 23. |

## Violet after the cutoff

| # | Where | Who | Violet now | Fallback |
|---|---|---|---|---|
| 23 | Acknowledgments (`../manuscript.tex`, before Authors' contributions; the form has the same text) | resolved | none | Resolved by Sterling on PR #151 (comment 8268907296, 2026-12-31, 5:20 pm MST), who confirmed the name and is fine with naming Xavier Zaitzeff. The sentence is plain text, without the bracket, in the manuscript, the Word copy, the ChemRxiv copy and the form: "The authors thank Xavier Zaitzeff for explaining Bayesian optimization to the student authors and for advice on data analysis." |
