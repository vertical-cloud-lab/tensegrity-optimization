# JMI submission form: text to paste

Everything the *Journal of Materials Informatics* submission form asks for,
in the order the form asks for it, prepared on 2026-12-29 for submission on
Thursday 2026-12-31. Items marked **[confirm]** need an
author; the one-line list is in [`coauthor-summary.md`](coauthor-summary.md).
The text here matches [`../manuscript.tex`](../manuscript.tex); if you edit
one, edit the other.

## Journal, article type and special topic

- **Journal:** *Journal of Materials Informatics* (OAE Publishing), submitted
  through the journal's online system (link on the
  [author instructions](https://www.oaepublish.com/jmi/author_instructions)).
- **Article type:** Research Article.
- **Submitting author:** Sterling G. Baird (decided on PR #151, 2026-12-30).
- **Special topic:** AI-Driven Inverse Design and Automated Platforms for
  Metamaterials ([topic page](https://www.oaepublish.com/specials/jmi.10531);
  guest editors Ankit Agrawal, Jie Wang, Sheng Sun). Closes 2026-12-31. The
  cover letter carries the required sentence "This article is for the
  Special Topic AI-Driven Inverse Design and Automated Platforms for
  Metamaterials."

## Title (14 words)

Experiment-Driven Bayesian Optimization of the Impact Response of
Multi-Material 3D-Printed Tensegrity-Inspired Structures

Running title, if asked (6 words): Bayesian Optimization of Printed
Tensegrity Cells

## Abstract (206 words; limit 250)

A planetary lander has to protect its payload from the shock of touchdown, and every gram of protection takes the place of payload. Lightweight structures of stiff struts and soft cables are promising shock absorbers, but a poorly chosen geometry can amplify a shock instead of reducing it, and their impact response is difficult to model. We therefore searched for good designs through physical experiments, using human-in-the-loop Bayesian optimization of 3D-printed tensegrity-inspired prisms. In each of three cycles, a Gaussian-process model recommended nine designs, and we printed them in polylactic acid and thermoplastic polyurethane, drop-tested them, and returned the results to the model. The model balanced two objectives: transmissibility, which is the peak acceleration at the top of the prism relative to that at its base, and a mass-weighted rebound index. For the final batch, the model correctly predicted, before printing, which four of the nine designs would reduce the shock. All four are wide, high-twist prisms with thin cables, and the best single print cut the peak acceleration by 20% (a transmissibility of 0.803). The full provenance of the research is public at https://github.com/vertical-cloud-lab/tensegrity-optimization, including the code, data, AI prompts, and team discussions, with each figure and table traced to the commit that holds it.

## Keywords (6; limit 3 to 6)

Bayesian optimization; mechanical metamaterials; tensegrity; additive
manufacturing; closed-loop experimentation; shock attenuation

## Authors (order as in the manuscript; affiliations unchanged)

All six: Department of Mechanical Engineering, Brigham Young University,
Provo, UT 84602, USA.

| # | Author | E-mail | ORCID | Notes |
|---|---|---|---|---|
| 1 | Marcus E. Madsen | marcus02@byu.edu | 0009-0006-1823-1896 | equal contribution (1 to 3) |
| 2 | Audrey K. Christiansen | yerdua95@byu.edu | 0009-0000-3334-5441 | equal contribution (1 to 3) |
| 3 | Jinkwan Han | ctrhjk@byu.edu | 0009-0007-6630-0654 | equal contribution (1 to 3) |
| 4 | Justin Bal | his BYU e-mail (Sterling has it) | 0009-0001-4300-1535 | not in the equal-contribution group |
| 5 | Jeffrey R. Hill | jeff.hill@byu.edu | 0000-0001-8427-0494 | corresponding author |
| 6 | Sterling G. Baird | sterling.baird@byu.edu | 0000-0002-4491-6876 | corresponding author; submitting author |

Marcus Madsen gave the e-mail and ORCID in row 1 on PR #76 (2026-12-29); the ORCID’s
check digit is valid. Jinkwan Han gave the e-mail and ORCID in row 3 on
PR #76 (2026-12-30), and confirmed there that `ctrhjk` is Jinkwan's GitHub
account; the ORCID’s check digit is valid. Sterling Baird gave the ORCID in row 6 on PR #151
(2026-12-30); its check digit is valid, and the public ORCID record carries
his name. The ORCID in row 5 comes from Jeff Hill's public ORCID record,
which lists BYU Mechanical Engineering and Sandia National Laboratories,
and Crossref gives the same iD for him on his 2026 tensegrity paper
(doi:10.3390/machines14020212); its check digit is valid. Jeff has not
confirmed it in this repository; it is used as the public record gives it. Audrey Christiansen gave the e-mail and ORCID in row 2
on PR #151 (comment 8268174079, 2026-12-31); the ORCID’s check digit is
valid. Justin Bal became an author
on PR #151 (2026-12-30), fourth and outside the co-first group. He gave
the ORCID in row 4 on PR #151 (comment 8271219738, 2027-01-01); its check
digit is valid, and the public ORCID record carries his name and Brigham
Young University. His e-mail is his BYU address, which Sterling has
(fallback 16 of [`fallbacks.md`](fallbacks.md), applied after the 4 pm
cutoff on 2026-12-31).

Correspondence: Jeffrey R. Hill and Sterling G. Baird, Department of
Mechanical Engineering, Brigham Young University, Provo, UT 84602, USA.

*Not to paste:* the cover letter makes no statement about the authors'
approval. In this repository, Sterling Baird (PR #151, comment
8259298080), Jinkwan Han (PR #151, comment 8266441126) and Marcus Madsen
(PR #151, comment 8267154486) approved the submission in writing on 2026-12-31, and
Justin Bal (PR #151, comment 8271219738) on 2027-01-01, in the words "I
approve the manuscript." Jinkwan's and Marcus's approvals name the JMI
submission; none of the three mentions the ChemRxiv preprint. Audrey
Christiansen and Jeff Hill have not approved it here yet, and approvals
given elsewhere, for example by e-mail, are not recorded here. Audrey wrote on PR #151 (comment
8268174079, 2026-12-31, 23:38 UTC) that she is still working on edits
that day, so her approval is still to come.

## Preprint and prior dissemination

- **Preprint:** none posted. The authors plan to post one on ChemRxiv
  under CC BY 4.0 (files and form fields in
  [`../chemrxiv/`](../chemrxiv/CHEMRXIV-SUBMISSION.md)). JMI's editorial
  policies (section 12.1) allow preprints and ask for the preprint's DOI and
  license; the cover letter gives the plan and the license and says the DOI
  will follow.
- *Not to paste:* the arXiv submission of 2026-11-28 (`submit/8442248`) was
  never announced. Sterling asked arXiv to withdraw it on 2026-12-30; arXiv
  has not confirmed yet.
- **Conference:** an extended abstract of early campaign results
  (IDETC2026-196415, Track DAC-10) was presented by Marcus Madsen on
  25 August 2026 at ASME IDETC-CIE 2026 (Houston, Texas, USA, 23 to 26
  August 2026). It was a presentation-only submission and is not in the
  conference proceedings. If the form asks for prior presentation, give
  the conference name, place and dates, as the cover letter does.
- *Not to paste:* Marcus gave the date and paper number on PR #151
  (2026-12-31). The proceedings are published in the ASME Digital
  Collection (the Design Automation Conference is Volumes 3A and 3B), but
  Crossref has no record with this number or the abstract's title, and
  doi:10.1115/DETC2026-196415 does not resolve (checked 2026-12-31).
  ASME's 2026 call for its Vibration and Noise track says that two-page
  presentation-only extended abstracts "are not published", and the
  abstract's pull request (#12) calls it a presentation-only abstract.
- **Elsewhere:** not under consideration by another journal.

## Declarations (as in the manuscript)

**Acknowledgments**

The authors thank Xavier Zaitzeff for explaining Bayesian optimization to
the student authors and for advice on data analysis.

**Authors' contributions** (evidence in [`credit-draft.md`](credit-draft.md))

Conceptualization: Baird SG, Hill JR. Methodology: Madsen ME,
Christiansen AK, Han J, Bal J, Baird SG. Investigation
(printing and drop testing): Madsen ME, Christiansen AK, Han J.
Validation: Christiansen AK, Han J (replicate study), Bal J
(video check of the rebound measurement). Data curation:
Madsen ME, Han J. Formal analysis: Baird SG, with the AI tools named
below; Bal J (high-speed video). Software and
visualization: Baird SG, with the AI tools named below. Resources (drop
tower and laboratory): Hill JR. Supervision: Hill JR, Baird SG. Project
administration: Baird SG. Funding acquisition: Hill JR, Baird SG.
Writing, original draft: Baird SG. Writing, review and editing: Madsen ME,
Christiansen AK, Han J, Bal J, Hill JR, Baird SG.

**Availability of data and materials**


The code and data behind this paper are public in the GitHub repository <https://github.com/vertical-cloud-lab/tensegrity-optimization>. Its code is released under the MIT license, and its data and figures under the Creative Commons Attribution 4.0 International license (CC BY 4.0). The repository file `LICENSES.md` (at commit [`6a2e11c`](https://github.com/vertical-cloud-lab/tensegrity-optimization/tree/6a2e11c70625a8cb79c0163a96a891c76310d5e3)) sets out these terms, which apply to every commit that we cite whether or not that commit contains the license files; the third-party files it lists keep their own terms. Supplementary Note 18 maps each table, figure, and analysis to the commit that holds it. The raw drop-tower captures (about 17 GB) and the high-speed videos (about 56 GB) are not in the repository, which holds the per-drop records, the tracking results, and annotated frames instead. The raw captures are on public Brigham Young University Box folders, listed in the manifests committed with each session (batch 2 has manifests for two of its nine sessions); the videos are available from the corresponding authors on request. Before publication, we will archive on Zenodo a version that includes all of the cited commits, and the raw captures as a separate dataset.

**AI and AI-assisted tools statement (Declaration of Generative AI Use)**

During the preparation of this work, the authors used Claude Code, GitHub Copilot, the Edison Scientific platform, and faster-whisper due to the amount of code, analysis, and writing that the project required. AI tools were integral to how the work was done: under our direction they were used throughout the project, for code, analysis, figures, and manuscript text, and we reviewed their output at every step. Claude Code (Anthropic) ran mostly as a GitHub Action, from June to December 2026, and in local command-line sessions from September to December 2026, with the models Claude Opus 4.8, Opus 5, Opus 5.5, Fable 5, Fable 5.1, and Fable 5.2. In December 2026, it also recomputed the hypervolume, ranking, and replicate numbers reported here from the archived data, audited the manuscript, and drafted the text revisions made in December 2026 (Claude Opus 5.5 and Fable 5.2). The GitHub Copilot coding agent, mostly with Claude Opus 4.6 to 4.8, worked on the project from March to July 2026, and Copilot code review, the Copilot command-line interface, and Copilot Autofix were used between March and June 2026. The Edison Scientific platform produced mock peer reviews of earlier drafts, literature and reference checks, the review of the objective choices described in Supplementary Note 7, and an audit of the simulated campaign, from February to September 2026. The faster-whisper speech-to-text model transcribed the co-authors' recorded reviews of the draft. Supplementary Materials 2 lists every prompt in the public record, word for word, with a guide to the team's technical discussion on GitHub, and its companion file gives the tools' posted outputs and that discussion in full; feedback from people outside the team that a prompt or post quotes is paraphrased. Section 2.6 names each tool, model, and maker and describes how we checked this work, and the repository file `manuscript/AI-USE.md` lists each tool, model, and access route as compiled on 2026-10-27; Supplementary Materials 2 covers the earlier and later sessions. The authors reviewed and edited all AI-generated content and accept full responsibility for the published material.

**Financial support and sponsorship**

This work was supported by a Brigham Young University Mentored Research
Grant awarded to J. R. Hill and S. G. Baird. The funder had no role in the
design of the study, in the collection, analysis, or interpretation of
data, or in the writing of the manuscript.

*Not to paste:* Sterling gave the first sentence on PR #151 (2026-12-31),
and confirmed there (comment 8268308552) that the funder had no role and
that the Mentored Research Grant is the only funding.
Jeff Hill and Sterling Baird were awarded the grant jointly in 2026, and
the award notice gives no award number, so leave any award-number field
in the journal's system empty. If the system asks for the funder, it is
Brigham Young University (Crossref Funder ID 10.13039/100006756).

**Conflicts of interest**

All authors declared that there are no conflicts of interest.

**Ethical approval and consent to participate:** Not applicable.

**Consent for publication:** Not applicable.

**Copyright:** © The Author(s) 2026.

## Suggested reviewers

Sterling chose these two on PR #151 (2026-12-30). Both have given the
authors feedback before, so each has a note for the editor below. JMI's
editorial policies (section 8.4) let a reviewer with a related interest
evaluate a manuscript when the editors are well informed of it.

| # | Reviewer | Affiliation | E-mail | Why this reviewer |
|---|---|---|---|---|
| 1 | Filipe Amarante dos Santos | Associate Professor, Department of Civil Engineering, NOVA School of Science and Technology (NOVA FCT), NOVA University Lisbon, Portugal | fpas@fct.unl.pt (official [department page](https://www.dec.fct.unl.pt/pessoas/docentes/filipe-p-santos); his [faculty site](https://docentes.fct.unl.pt/fpas) has a contact form instead) | Printed tensegrity structures: "Toward a Novel Energy-Dissipation Metamaterial with Tensegrity Architecture" (*Adv. Mater.* 2023, https://doi.org/10.1002/adma.202300639), which the paper cites, and "Tensegrity metastructure with tunable stiffness, strength, and energy dissipation" (*Extreme Mech. Lett.* 2025, https://doi.org/10.1016/j.eml.2025.102420). |
| 2 | Juan E. Florez-Coronel | PhD student, Department of Mechanical Engineering, Texas A&M University, USA | Sterling has the address | Bayesian optimization: "Multiobjective Batch Bayesian Optimization of Shape-Memory Polymer Hook Fasteners for Programmable Interlocking Systems" (ASME SMASIS 2026, https://doi.org/10.1115/smasis2026-190820) and "Mapping of microstructure transitions during rapid alloy solidification using Bayesian-guided phase-field simulations" (*Acta Mater.* 2025, https://doi.org/10.1016/j.actamat.2025.121354). |

**Notes for the editor**, one per reviewer. Paste each into the form's
comment field for that reviewer. If the form has no such field, add both
to the cover letter after "Suggested reviewers are listed in the
submission form."

1. Filipe Amarante dos Santos met once with student authors of this work,
   on 2026-07-23, and gave general feedback on the project; he is not a
   co-author or collaborator on this work.
2. Juan E. Florez-Coronel met with student authors of this work in October
   2026 and sent comments on our optimization code, some of which led to the
   re-analysis of the surrogate model that the paper reports; he is not a
   co-author or collaborator on this work.

What the project's threads show, checked on 2026-12-30:

- **Santos:** he agreed by e-mail to meet ([PR #41, 2026-07-16](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/41#issuecomment-4994551651)),
  and Marcus posted the meeting notes on 2026-07-23
  ([PR #41](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/41#issuecomment-5060966013)): comments on the approach
  as a whole (without prestress the printed cells are tensegrity-inspired;
  drop tests are hard to model; try FEA and quasi-static tests; ways to
  print a prestressed cell), which led to the literature survey on
  [issue #87](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/87). He offered to meet again; no second meeting
  is recorded.
- **Florez-Coronel:** Jinkwan e-mailed him on 2026-09-03 to discuss
  Bayesian optimization, with Audrey, Marcus and Sterling copied
  ([PR #41](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/41#issuecomment-5519225828)). Sterling posted his
  written review of the optimization code, eight points addressed to
  "Jinkwan and team", on [PR #121 on 2026-11-10](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/121#issuecomment-6772622592).
  The learned-noise re-analysis in Section 3.4 and Supplementary Figures 5
  and 6 (`analysis/bo-review/` at `7fce855`) answers that review. The
  threads do not record the October meeting; that date is Sterling's.
- **Justin Bal** (an author since 2026-12-30): neither contact names him.
  His first post on the repository is on 2026-09-29 ([issue #114](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/114)),
  after the Santos meeting, and the threads do not say who attended the
  October meeting with Florez-Coronel. The notes above therefore say
  "student authors of this work", not "the student authors".
- **Both:** neither is an author or one of the project's collaborators
  (Dotov and Gu, [issue #135](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/135)); neither is on the JMI
  boards or a guest editor of the special topic; and their OpenAlex records
  (all works since 2021, scanned locally for the five original author
  surnames) show no work co-authored with any author. For Bal, added on
  2026-12-30, their works since 2021 listed by their ORCID records and
  Crossref (Santos 21, Florez-Coronel 1) were scanned locally for the
  surname, with no match. Neither is at BYU or at one of Sterling's
  institutions.

Editors with ties to the authors (for the editor's information, if the
form asks): Taylor D. Sparks (Junior Editorial Board; Sterling's PhD
advisor and a frequent co-author), Sergei V. Kalinin (Associate Editor;
co-author with Sterling, 2023 and 2026), Jason Hattrick-Simpers (Junior
Editorial Board; co-author with Sterling, 2026).

Opposed reviewers: none.

### Backups, if the form asks for more

The earlier list. Andrea Micheletti (B4) agreed in July 2026 to meet with
the students ([PR #41, 2026-07-16](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/41#issuecomment-4994551651));
no meeting notes were posted, so ask Marcus whether it happened, and if
Micheletti is listed, declare the contact to the editor as for the two
above.

Checked on 2026-12-29 by an agent session against each candidate's
OpenAlex record (all works since 2021, matched by author ID and ORCID,
scanned locally for the five author surnames), the official faculty
pages, the special topic's guest editors, the JMI boards, and Sterling's
publication list and institutions (BYU, Colorado School of Mines, NASA
Langley, University of Utah, Acceleration Consortium, Meta). The authors'
names were not sent to any outside service. All five pass all four checks:
no co-authored work since 2021, not at BYU, not a guest editor, no shared
institution with Sterling. On 2026-12-30 the five and the two alternates
were also checked for the new author, Bal: their works since 2021 listed by
their ORCID records and Crossref, scanned locally, have no co-author with
that surname.

| # | Reviewer | Affiliation | E-mail (official page) | Why this reviewer |
|---|---|---|---|---|
| B1 | Julián J. Rimoli | University of California, Irvine (Mechanical and Aerospace Engineering) | jrimoli@uci.edu | Co-authored "Design and impact response of 3D-printable tensegrity-inspired structures" (*Mater. Des.* 2019, https://doi.org/10.1016/j.matdes.2019.107966): printed tensegrity-inspired cells under impact. Becomes UC Irvine's Dean of Engineering on 2027-01-01, so may decline. |
| B2 | Aldair E. Gongora | Lawrence Livermore National Laboratory (Materials Engineering Division) | gongora1@llnl.gov | Lead author of "A Bayesian experimental autonomous researcher for mechanical design" (*Sci. Adv.* 2020, https://doi.org/10.1126/sciadv.aaz1708): Bayesian optimization with printed and mechanically tested structures. Often co-authors with Keith A. Brown (excluded below), a second-degree tie only. |
| B3 | Miguel A. Bessa | Brown University (School of Engineering) | miguel_bessa@brown.edu | Co-authored "Multi-objective Bayesian optimisation of spinodoid cellular structures for crush energy absorption" (*Comput. Methods Appl. Mech. Eng.* 2025, https://doi.org/10.1016/j.cma.2025.117890). |
| B4 | Andrea Micheletti | University of Rome Tor Vergata (Civil Engineering and Computer Science Engineering) | micheletti@ing.uniroma2.it | Co-authored "Fabrication and experimental characterisation of a bistable tensegrity-like unit for lattice metamaterials" (*Addit. Manuf.* 2022, https://doi.org/10.1016/j.addma.2022.102946): a printed tensegrity unit cell for metamaterials. |
| B5 | Dennis M. Kochmann | ETH Zurich (Mechanical and Process Engineering) | dmk@ethz.ch | Co-authored "Spatially-graded 3D-printed viscoelastic truss metamaterials for impact trajectory control and energy absorption" (*Theor. Appl. Mech. Lett.* 2024, https://doi.org/10.1016/j.taml.2024.100553). Heads his department, so may decline. |

Alternates, in order:

| # | Reviewer | Affiliation | E-mail | Why |
|---|---|---|---|---|
| A1 | Jordan R. Raney | University of Pennsylvania (Mechanical Engineering and Applied Mechanics) | raney@seas.upenn.edu | "Accelerated Design of Architected Materials with Multifidelity Bayesian Optimization" (*J. Eng. Mech.* 2023, https://doi.org/10.1061/jenmdt.emeng-7033). |
| A2 | A. Gilad Kusne | NIST (Materials Measurement Science Division) | aaron.kusne@nist.gov | "Human-in-the-loop for Bayesian autonomous materials phase mapping" (*Matter* 2024, https://doi.org/10.1016/j.matt.2024.01.005). He co-authored with guest editor Agrawal in 2019 and 2020; that is not a conflict with the authors. |

Left off on purpose:

- **Keith A. Brown** (Boston University): co-authored with Sterling in 2023
  (https://doi.org/10.1039/d3dd00143a) and 2026 (ChemRxiv,
  https://doi.org/10.26434/chemrxiv.10001836/v1). Cited in the paper, but
  a conflict.
- **Kristofer G. Reyes** (University at Buffalo): Acceleration Consortium
  ties that overlap Sterling's time there. Reinstate only if judged
  acceptable.
- **Christopher Hoyle**: a good fit ("Human-in-the-Loop Bayesian
  Optimization for Artificial Intelligence-Guided Design", *J. Mech. Des.*
  2026, https://doi.org/10.1115/1.4070429), but his current affiliation
  could not be confirmed.

## Files to upload

| File | What it is |
|---|---|
| [`../template/manuscript-jmi.pdf`](../template/manuscript-jmi.pdf) | Manuscript, PDF, in JMI's LaTeX template (23 pages) |
| [`../template/manuscript-jmi-latex.zip`](../template/manuscript-jmi-latex.zip) | Manuscript source, LaTeX in JMI's template: one zip with `manuscript.tex`, `manuscript.bbl`, `references.bib`, the template's `oae.cls`, `oae.bst` and images, and the figures (`figure1.pdf` to `figure6.png`). It compiles by itself with `xelatex manuscript`, run twice |
| [`../supplementary.pdf`](../supplementary.pdf) | Supplementary Materials |
| [`../ai-history/ai-history.pdf`](../ai-history/ai-history.pdf) | Supplementary Materials 2: History of the AI prompts, posted outputs and technical discussion behind this study (410 pages, 13.2 MB) |
| [`../ai-history/ai-history-outputs.html`](../ai-history/ai-history-outputs.html) | Its companion file: every posted output in full (Part 1) and every post by a person, thread by thread (Part 2) (10.7 MB): upload it if the system takes an HTML supplementary file, otherwise as a zip, or point to it in the repository |
| [`../graphical-abstract/graphical-abstract.png`](../graphical-abstract/graphical-abstract.png) | Graphical abstract, 1418 x 827 px (JMI minimum 1228 x 730 px) |
| [`cover-letter.pdf`](cover-letter.pdf) (or [`cover-letter.docx`](cover-letter.docx)) | Cover letter, one page |
| figure files, if asked | `figure1.pdf` to `figure6.png` in the LaTeX zip, which are `jmi/figures/overview-loop.pdf`, `figures/design-space.pdf`, `figures/analysis/transmissibility-trace-57vqhX-drop50.pdf`, `figures/bo/t3-prism-bo-front-evolution.pdf`, `figures/bo/t3-prism-bo-round4-predicted-vs-actual.pdf`, `figures/analysis/round3-three-print.png` |

Backup, only if the submission system refuses LaTeX: [`../manuscript.docx`](../manuscript.docx),
the Word copy (JMI also takes DOC or DOCX with editable equations and
tables), with [`../manuscript.pdf`](../manuscript.pdf) as its PDF.

Counts: 6 figures and 6 tables in the main text, 8 figures and 10 tables in
the Supplementary Materials, 73 references in the main reference list. Supplementary Materials 2: 410 pages, 8 tables and 2 figures, with a companion HTML file.
