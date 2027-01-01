# Authors' contributions: draft with the evidence for each role

This is the evidence behind the draft "Authors' contributions" paragraph in
[`../manuscript.tex`](../manuscript.tex) (Declarations). It was assembled on
2026-12-29 from this repository's issues, pull requests and commits, and
Justin Bal's roles were added on 2026-12-30 from issues
[#114](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/114) and [#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134), when Sterling made him an author
(fourth, outside the co-first group; PR #151). **Every
line is a draft for the named author to confirm, change or delete.** The
repository only records what was posted on GitHub, so work done in the lab,
in meetings or by e-mail is missing from it, and a role with thin evidence
here may still be right.

Jinkwan Han answered on PR #151 (comment 8266441126, 2026-12-31). Asked to
confirm his Validation role, his other roles (Methodology, Investigation,
Data curation, and Writing, review and editing) and the account of plate 1
in Supplementary Note 11, he wrote: "I confirm all the descriptions you
asked me for". All of his roles are now plain text in the manuscript.

Audrey Christiansen answered other questions on PR #151 (comment
8268174079, 2026-12-31: the TPU temperature and nozzle, her e-mail and
ORCID iD) but not yet the Validation role. After the 4 pm cutoff on
2026-12-31 the fallback in `fallbacks.md` (items 4 and 5) was applied at
Sterling's request (PR #151, comment 8268308552): the draft note is gone,
and the roles of Christiansen AK and Bal J below are printed in black, as
drafted from the evidence here. Either of them can still correct them.

Justin Bal approved the manuscript on PR #151 (comment 8271219738,
2027-01-01: "I approve the manuscript.") and gave his ORCID iD. He did not
comment on his roles separately; the manuscript he approved gives them as
drafted here.

Roles follow the 14 CRediT roles. JMI prints them as "Role: Surname
Initials", which is the form the manuscript uses.

| Role | Draft | Evidence in the repository | To confirm |
|---|---|---|---|
| Conceptualization | Baird SG, Hill JR | Sterling's accounts opened the first project issues on 2026-05-08 and 2026-05-09 ([#36](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/36) first drop test, [#46](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/46) egg drop, [#51](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/51) anchor-bulb joints). Nothing in the repository records Jeff Hill's part in the idea. | Hill: keep or drop. Should Madsen be added, given [#85](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/85) (he defined the search space)? |
| Methodology | Madsen ME, Christiansen AK, Han J, Bal J, Baird SG | Bal: the video method of [#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134) (comment 6905621124, 2026-11-16: track the tip that carries the accelerometer, scale pixels by the printed height, average before and after impact, compare with the integrated accelerometer), the final velocity taken as the peak upward velocity after impact (comment 7752944511, 2026-12-15), and the work analysis of [#114](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/114) with his own scripts, checked against a polynomial with a known integral (comment 5899147207, 2026-09-29; corrected 6009332844, 2026-10-06). Madsen: search space and constraints [#85](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/85), tendon print angles [#61](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/61), accelerometer tuning [#71](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/71), felt-stack alternatives [#88](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/88). Christiansen: the first manual multi-material slice with hand-placed supports (PR #35 comment 4520949470, 2026-05-22) and the batch-2 slice with manual supports and print presets (PR #35 comment 5374553137, 2026-08-21); support-painting thread [PR #66](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/66). Han: drop-tower use protocol ([#115](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/115), opened by `ctrhjk`). Baird: optimization set-up and objectives ([PR #125](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/125), [PR #128](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/128)). | All four; Bal (black after the cutoff). |
| Investigation (printing and drop testing) | Madsen ME, Christiansen AK, Han J | Madsen: print log of the campaign batches [#98](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/98), H2D nozzle diagnosis [#96](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/96), annotated batch-4 plate (PR #86 comment 5673269973, 2026-09-15). Han: as-printed photos in the print log (issue #98 comment 5637649574, 2026-09-11, including corny7), drop-tower threads [#115](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/115) and [#91](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/91), the TPU assist module brought up (PR #35 comment 4910591253, 2026-07-08) and the CAD edited (comment 4927574805) as `ctrhjk`. Christiansen: print trials and the fixes for nozzle clogging and humidity (PR #35 comments 4835595840 and 4836214692, 2026-06-29), plate files for later batches ([PR #102](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102), 2026-08-31 to 2026-09-16). | Who printed and who dropped which batches. (For the replicates, answered by Madsen on PR #76 on 2026-12-29: Christiansen printed the plates and Han tested plate 1.) |
| Data curation | Madsen ME, Han J | Print logs and masses in [#98](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/98); the drop sessions are on the lab's Box share. The repository does not record who uploaded the sessions. | Madsen, Han; add Christiansen if Audrey uploaded sessions. |
| Formal analysis | Baird SG; Bal J (high-speed video) | The analysis pull requests were opened by Sterling's prompts to the AI tools named in the AI statement (for example [PR #67](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67), [PR #74](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/74), [PR #125](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/125)). Bal: opened [#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134) (2026-11-10), directed its six rounds of video analysis (2026-11-16 to 2026-12-15), and wrote the report on the rebound measurements (comment 7874260760, 2026-12-19; corrected version, comment 8212012595, 2026-12-30); the work analysis of [#114](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/114) (2026-09-29 to 2026-10-13). Madsen asked for and checked several analyses ([#71](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/71), [#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134)). | Baird; Bal (black after the cutoff); Madsen? |
| Software | Baird SG | Optimization, processing and figure code written by AI tools at Sterling's direction (repository history). | Baird. |
| Validation | Christiansen AK, Han J (replicate study); Bal J (video check of the rebound measurement) | Madsen on PR #76 (2026-12-29): Christiansen printed the replicate plates and Han began testing them; testing stopped when the base accelerometer's cable broke. Record: the plate 2 and 3 print files, made at Christiansen's request (PR #102 comment 6156072135, 2026-10-13); the plate-1 analysis, run at `ctrhjk`'s request with the masses from the 2026-10-17 print log (PR #86 comment 6275768282, 2026-10-19). Bal, on [#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134): checked the tracking in the check video and the height frames and found that rounds 1 to 3 had followed the wrong tip (comment 7432535949, 2026-12-05); found that the final velocity had been read while specimens were still compressed (7472000136, 2026-12-07); asked for the ballistic and integrated-accelerometer readings to be checked against the video (6927577947, 2026-11-16; 7368328546, 2026-12-03). | Christiansen, Bal: black after the cutoff, not confirmed. Han confirmed it on PR #151 (comment 8266441126, 2026-12-31). |
| Visualization | Baird SG | Figure scripts in the repository. Photos in the figures: Han (print log, issue #98 comment 5637649574), Madsen (painted-support slice view, PR #35 comment 5110159623, and plate annotations), Baird (batch-2 grid, PR #102 comment 5401263050). | Add the photographers? |
| Resources | Hill JR | The drop tower and laboratory (no repository record). | Hill. |
| Supervision | Hill JR, Baird SG | Sterling's reviews and requests across the issues and PRs; Hill: no repository record. | Hill. |
| Project administration | Baird SG | Issue and PR management throughout. | Baird. |
| Funding acquisition | Hill JR, Baird SG | Sterling on PR #151 (2026-12-31): J. R. Hill and S. G. Baird were awarded the Brigham Young University Mentored Research Grant jointly in 2026, and the award notice gives no award number. The Financial support statement now names the grant and both holders. | Settled by Sterling (no longer violet). |
| Writing: original draft | Baird SG | Drafted with AI tools at Sterling's direction (AI statement). | Baird. |
| Writing: review and editing | all six | Bal: his comment on how far the paper can rest on the video data ([#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134) comment 8212012595, 2026-12-30: too few samples to establish significance) and his report on the rebound measurements. Madsen: recorded reviews (PR #76 comments 5529992665, 2026-09-03, and 5894744398, 2026-09-29) and an annotated PDF (6371280517, 2026-10-23). Christiansen: annotated PDF (6372860104, 2026-10-23). Group review by Madsen, Christiansen and Han (6670196820, 2026-11-05). Hill: no repository record. | Each author, after reading this version (Bal's is black after the cutoff). |

## Questions that decide the paragraph

1. Is the GitHub account `ctrhjk` Jinkwan Han? Yes: Jinkwan Han confirmed it
   on PR #76 (2026-12-30). Madsen had named `ctrhjk` as Jinkwan on PR #76
   (2026-12-29), and the drop-tower SOP commit `be4fbdd` carries the trailer
   "Jinkwan Han" with that account.
2. Equal contributions: the November 2026 draft marked two groups
   (Madsen, Christiansen and Han; Hill and Baird). Sterling removed the
   marker for Hill and Baird on PR #151 (comment 8274959976, 2027-01-01), so
   the author line now marks only Madsen, Christiansen and Han as equal
   contributors, and Hill and Baird remain the corresponding authors.
   Justin Bal, an author since 2026-12-30, is not in the group.
3. Should the student who did the video analysis of the rebound
   ([#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134))
   be named? Sterling first decided on PR #151 (2026-12-30) to thank
   Justin Bal in the Acknowledgments, and later that day made him an author
   instead: fourth, outside the co-first group. The Acknowledgments no
   longer name him.
4. Roles not proposed for Bal, for him to raise if they apply: Software
   (the tracking code was written by Claude Code at his direction; his own
   scripts on #114 are for the work analysis, which the paper does not
   use), Investigation (the record does not show him printing or filming
   specimens) and Visualization (the figures of his report were produced by
   Claude Code, as its captions say).
