# Authors' contributions: draft with the evidence for each role

This is the evidence behind the draft "Authors' contributions" paragraph in
[`../manuscript.tex`](../manuscript.tex) (Declarations). It was assembled on
2026-12-29 from this repository's issues, pull requests and commits. **Every
line is a draft for the named author to confirm, change or delete.** The
repository only records what was posted on GitHub, so work done in the lab,
in meetings or by e-mail is missing from it, and a role with thin evidence
here may still be right.

Roles follow the 14 CRediT roles. JMI prints them as "Role: Surname
Initials", which is the form the manuscript uses.

| Role | Draft | Evidence in the repository | To confirm |
|---|---|---|---|
| Conceptualization | Baird SG, Hill JR | Sterling's accounts opened the first project issues on 2026-05-08 and 2026-05-09 ([#36](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/36) first drop test, [#46](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/46) egg drop, [#51](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/51) anchor-bulb joints). Nothing in the repository records Jeff Hill's part in the idea. | Hill: keep or drop. Should Madsen be added, given [#85](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/85) (he defined the search space)? |
| Methodology | Madsen ME, Christiansen AK, Han J, Baird SG | Madsen: search space and constraints [#85](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/85), tendon print angles [#61](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/61), accelerometer tuning [#71](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/71), felt-stack alternatives [#88](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/88). Christiansen: the first manual multi-material slice with hand-placed supports (PR #35 comment 4520949470, 2026-05-22) and the batch-2 slice with manual supports and print presets (PR #35 comment 5374553137, 2026-08-21); support-painting thread [PR #66](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/66). Han: drop-tower use protocol ([#115](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/115), opened by `ctrhjk`). Baird: optimization set-up and objectives ([PR #125](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/125), [PR #128](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/128)). | All four. |
| Investigation (printing and drop testing) | Madsen ME, Christiansen AK, Han J | Madsen: print log of the campaign batches [#98](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/98), H2D nozzle diagnosis [#96](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/96), annotated batch-4 plate (PR #86 comment 5673269973, 2026-09-15). Han: as-printed photos in the print log (issue #98 comment 5637649574, 2026-09-11, including corny7), drop-tower threads [#115](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/115) and [#91](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/91). Christiansen: print trials and the fixes for nozzle clogging and humidity (PR #35 comments 4835595840 and 4836214692, 2026-06-29), plate files for later batches ([PR #102](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102), 2026-08-31 to 2026-09-16). `ctrhjk`: brought up the TPU assist module (PR #35 comment 4910591253, 2026-07-08) and edited the CAD (comment 4927574805). | Who printed and who dropped which batches. (For the replicates, answered by Madsen on PR #76 on 2026-12-29: Christiansen printed the plates and Han tested plate 1.) |
| Data curation | Madsen ME, Han J | Print logs and masses in [#98](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/98); the drop sessions are on the lab's Box share. The repository does not record who uploaded the sessions. | Madsen, Han; add Christiansen if Audrey uploaded sessions. |
| Formal analysis | Baird SG | The analysis pull requests were opened by Sterling's prompts to the AI tools named in the AI statement (for example [PR #67](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67), [PR #74](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/74), [PR #125](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/125)). Madsen asked for and checked several analyses ([#71](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/71), [#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134)). | Baird; Madsen? |
| Software | Baird SG | Optimization, processing and figure code written by AI tools at Sterling's direction (repository history). | Baird. |
| Validation | Christiansen AK, Han J | Madsen on PR #76 (2026-12-29): Christiansen printed the replicate plates and Han began testing them; testing stopped when the base accelerometer's cable broke. Record: the plate 2 and 3 print files, made at Christiansen's request (PR #102 comment 6156072135, 2026-10-13); the plate-1 analysis, run at `ctrhjk`'s request with the masses from the 2026-10-17 print log (PR #86 comment 6275768282, 2026-10-19). | Christiansen, Han: confirm. |
| Visualization | Baird SG | Figure scripts in the repository. Photos in the figures: Han (print log, issue #98 comment 5637649574), Madsen (painted-support slice view, PR #35 comment 5110159623, and plate annotations), Baird (batch-2 grid, PR #102 comment 5401263050). | Add the photographers? |
| Resources | Hill JR | The drop tower and laboratory (no repository record). | Hill. |
| Supervision | Hill JR, Baird SG | Sterling's reviews and requests across the issues and PRs; Hill: no repository record. | Hill. |
| Project administration | Baird SG | Issue and PR management throughout. | Baird. |
| Funding acquisition | Hill JR, Baird SG | The manuscript names the BYU Mentored Research Grant program; the award number and holder are not recorded. | Hill or Baird: holder and award number. |
| Writing: original draft | Baird SG | Drafted with AI tools at Sterling's direction (AI statement). | Baird. |
| Writing: review and editing | all five | Madsen: recorded reviews (PR #76 comments 5529992665, 2026-09-03, and 5894744398, 2026-09-29) and an annotated PDF (6371280517, 2026-10-23). Christiansen: annotated PDF (6372860104, 2026-10-23). Group review by Madsen, Christiansen and Han (6670196820, 2026-11-05). Hill: no repository record. | Each author, after reading this version. |

## Questions that decide the paragraph

1. Is the GitHub account `ctrhjk` Jinkwan Han? Yes: Madsen named `ctrhjk` as
   Jinkwan on PR #76 (2026-12-29), and the drop-tower SOP commit `be4fbdd`
   carries the trailer "Jinkwan Han" with that account.
2. Equal contributions: the author line keeps the preprint's two groups
   (Madsen, Christiansen and Han; Hill and Baird). Keep them?
3. Should the student who did the video analysis of the rebound
   ([#134](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/134))
   be named in the Acknowledgments? Yes: Sterling decided on PR #151
   (2026-12-30) to thank Justin Bal by name, and the manuscript now does.
