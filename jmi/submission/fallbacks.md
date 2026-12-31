# Violet items and their fallbacks (not applied)

Written on 2026-12-31 for the JMI submission planned for 5 to 6 pm Mountain
Standard Time that day. Each item below is violet in the files because a
named author still has to supply or confirm it. If no answer comes by
4 pm Mountain Standard Time (23:00 UTC), use the fallback: each one is a
true statement that leaves the detail out or says that it was not recorded.
None of the fallbacks has been applied. Items 6 and 19 have since been
answered and are kept, marked resolved, so that the numbers stay the same.
After applying any of the fallbacks, rebuild
as in [`../README.md`](../README.md) and check that no violet text is left
in the files that go to the journal (`grep -n 'confirm{' ../manuscript.tex
../supplementary.tex`; `toconfirm` in `cover-letter.md`).

## Manuscript (`../manuscript.tex`; the Word and ChemRxiv copies follow it)

| # | Where | Who | Violet now | Fallback |
|---|---|---|---|---|
| 1 | Section 2.1, design parameterization | Marcus | "..., so that the strut-end joint (Section 2.2) and the print process are the same for every specimen [Marcus: confirm the reason]" | Delete the violet clause, so the sentence ends "We also hold the material pair fixed, PLA struts and TPU 85A tendons." |
| 2 | Section 2.2, fabrication | Audrey | "The standard TPU nozzle it replaced was also 0.6 mm. [Audrey: confirm; ...]" | Delete the sentence. The Supplementary Materials keep what the record shows (fallback 8). |
| 3 | Section 2.3, drop tests | Marcus | "We tied the top sensor's cable off to the fixture. [Marcus: confirm.]" (The base sensor, held with wax and taped over, and the cord tension, not measured, are now plain text: Marcus on PR #151, 2026-12-31.) | Delete the sentence. Supplementary Note 7 keeps what the run notes before the campaign say. |
| 4 | Authors' contributions, note | Justin, Audrey, Jinkwan | "[Draft from the project record; the roles in violet are for Bal J, Christiansen AK and Han J to confirm; ...]" | Delete the note. |
| 5 | Authors' contributions, roles | Justin (Bal J), Audrey and Jinkwan (Validation) | the names in violet | Keep the roles of Bal J, Christiansen AK and Han J in black: each is backed by their own posts or Marcus's account in [`credit-draft.md`](credit-draft.md), and each author approves the paper with the submission. (Funding acquisition, Hill JR and Baird SG, is already in black: Sterling on PR #151, 2026-12-31.) |
| 6 | Financial support | resolved | none | Resolved by Sterling on PR #151 (2026-12-31): "This work was supported by a Brigham Young University Mentored Research Grant awarded to J. R. Hill and S. G. Baird." The award notice gives no award number, so the placeholder is gone. |
| 7 | Financial support | Jeff or Sterling | "The funder had no role in the design of the study, ... [Jeff or Sterling: confirm.]" | Delete the sentence. JMI asks for the funder's role (author instructions, section 2.3.3.5), so Sterling can confirm it himself at submission instead. |

## Supplementary Materials (`../supplementary.tex`)

| # | Where | Who | Violet now | Fallback |
|---|---|---|---|---|
| 8 | Supplementary Note 5, printing | Audrey | "Before the change the TPU printed through a standard 0.6 mm nozzle. [Audrey: confirm; the slicer projects set 0.6 mm, and M. E. Madsen recalls 0.6 mm.]" | "Before the change the TPU printed through a standard nozzle; the slicer projects set 0.6 mm, and M. E. Madsen recalls 0.6 mm." |
| 9 | Supplementary Table 2, nozzle row | Audrey | "0.6 mm standard, then 0.6 mm HF" (first 0.6 mm violet) | "standard, then 0.6 mm HF" |
| 10 | Supplementary Table 2, TPU temperature | Audrey | "240" | Print 240 in black: its footnote b already says it is as recorded in the archived slicer projects of the seed and batch-2 plates. |
| 11 | Supplementary Table 2, footnote a | Audrey | "standard nozzle (0.6 mm; Audrey to confirm) until the clog" | "standard nozzle until the clog" |
| 12 | Supplementary Table 3 caption | Audrey | "standard TPU nozzle (0.6 mm), before the change" | "standard TPU nozzle, before the change" |
| 13 | Supplementary Note 7, sensor mounting | Marcus | ", as it was in the campaign [Marcus: confirm]", after "Run notes from drop tests before the campaign also describe the top sensor's cable as tied off to a rod of the fixture" | Delete the violet clause, so the sentence ends "...tied off to a rod of the fixture." That sentence is true as it stands: the run notes before the campaign say so (`data/drop-tests/drift-calibration2/README.md` at commit f6471ad). |

## Cover letter (`cover-letter.md`)

| # | Who | Violet now | Fallback |
|---|---|---|---|
| 14 | Marcus | "[Marcus: keep or delete. An extended abstract of early campaign results was presented at the ASME IDETC-CIE 2026 conference.]" | Delete the sentence. The repository holds the extended abstract and slides, but no record says that it was presented or is in the proceedings. |

## Submission form (`submission-form.md`; typed into the journal's system, not uploaded)

| # | Who | Open now | Fallback |
|---|---|---|---|
| 15 | Audrey | BYU e-mail (pending her approval) and ORCID iD | Her BYU e-mail, as decided for the five original authors on 2026-09-15; leave the ORCID field empty if the system allows it. |
| 16 | Justin | e-mail and ORCID iD | His BYU e-mail, which Sterling has; leave the ORCID field empty if the system allows it. |
| 17 | Jeff | ORCID iD 0000-0001-8427-0494, taken from his public ORCID record | Leave the field empty if the system allows it, or use the public record, which carries his name and his 2026 paper in *Machines*. |
| 18 | Marcus | Conference line (IDETC-CIE 2026) | Leave it out, as in fallback 14. |
| 19 | resolved | award number | Resolved, as item 6: the award notice gives no award number, so leave any award-number field empty. The funder is Brigham Young University (Crossref Funder ID 10.13039/100006756). |
| 20 | Jeff or Sterling | funder's role | As fallback 7. |
| 21 | Justin | whether he met F. A. Santos or J. E. Florez-Coronel | Delete the bracket. The note already says "student authors of this work", which is true either way. |

The ChemRxiv guide (`../chemrxiv/CHEMRXIV-SUBMISSION.md`) has the same
open fields (Audrey's and Justin's rows) and a Journal field
to fill once the paper is submitted. ChemRxiv waits until arXiv confirms
the withdrawal, so it is not part of the 2026-12-31 submission.
