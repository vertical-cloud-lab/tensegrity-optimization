# ChemRxiv: what to enter in the submission form

Prepared 2026-12-30 on PR #151. **Nothing has been posted.** The layout follows the
powder-doser project's guide (`paper/chemrxiv/CHEMRXIV-SUBMISSION.md` on its branch
`claude/issue-239-20261230-0508`).

**arXiv.** The arXiv submission of this paper (`submit/8442248`, 2026-11-28) was held in
moderation and never announced. Sterling asked arXiv to withdraw it on 2026-12-30; arXiv has
not confirmed yet. The plan is to post on ChemRxiv instead. The folder `arxiv/` is kept as it
was submitted.

## Does the paper fit ChemRxiv?

Probably, under Materials Science, but it sits at the edge of ChemRxiv's scope.

- ChemRxiv's author FAQ says that its "focus is technical research findings covering the
  chemical sciences and related fields", and that a preprint must fall "broadly in the
  ChemRxiv subject categories". Curators decline content that "cannot be plausibly categorized
  using one of the ChemRxiv subjects" ([author FAQ](https://chemrxiv.org/engage/chemrxiv/contact-information?show=faqs),
  [submission guide](https://chemrxiv.org/engage/chemrxiv/submission-information?show=submission-guide),
  [policies](https://chemrxiv.org/engage/chemrxiv/about-information?show=about-policies)).
- The paper is a materials-design study: Bayesian optimization of a 3D-printed architected
  cell made of two polymers (PLA and TPU), with every evaluation a physical drop test.
  Materials Science is a ChemRxiv category, and closed-loop optimization of materials is common
  there. But the paper has no chemistry beyond the choice and printing of the two polymers, so a
  curator could decline it as out of scope. If that happens, arXiv (once the withdrawal is
  confirmed, in physics.app-ph or cond-mat.mtrl-sci) or an engineering preprint server are the
  alternatives.

Other rules that apply:

- **Posted elsewhere.** ChemRxiv's policies say that authors "may not upload content to
  ChemRxiv that has been previously posted elsewhere, even if it has been posted on another
  preprint server". The arXiv submission was never posted, so the rule does not bar this
  paper. Wait for arXiv to confirm the withdrawal anyway, so the paper cannot appear on both.
- **The journal.** ChemRxiv accepts work that has been submitted to a journal but not
  accepted, and asks authors to check the journal's policy. JMI's
  [editorial policies](https://www.oaepublish.com/jmi/editorial_policies) (section 12.1) let
  authors post preprints and ask them to give the preprint's DOI and license in the cover
  letter. The cover letter says that the authors plan to post on ChemRxiv under CC BY 4.0, so
  send JMI the DOI once ChemRxiv assigns it.
- **AI use.** ChemRxiv asks that AI tools be named in the text, with how they were used, and
  not listed as authors. The paper does this in the AI and AI-assisted tools statement and in
  Section 2.6.
- **Layout.** ChemRxiv posts the PDF as uploaded, without copyediting or typesetting, and asks
  for figures and tables near their text, at 300 dpi or more. The PDF below has no journal
  template or logo. chemrxiv.org returns 403 to this runner, so the quotes above are from
  archived copies of the FAQ (2025-10-15), the submission guide (2025-12-27) and the policies
  (2025-08-12) on the Internet Archive; check the live pages when you post.

## Files

| Upload as | File |
|---|---|
| Main content (PDF) | [`tensegrity-chemrxiv.pdf`](tensegrity-chemrxiv.pdf): plain one-column layout, figures and tables next to their text |
| Supporting material | [`../supplementary.pdf`](../supplementary.pdf), the Supplementary Materials |
| Supporting material | [`../ai-history/ai-history.pdf`](../ai-history/ai-history.pdf), Supplementary Materials 2 |
| Supporting material | [`../ai-history/ai-history-outputs.html`](../ai-history/ai-history-outputs.html), the companion file of Supplementary Materials 2 |

The paper names these files, so upload them under these names.

[`make_chemrxiv.py`](make_chemrxiv.py) builds the PDF from `jmi/manuscript.tex`, so this
version has no text of its own to keep up to date. It changes only file paths, adds the
license to the Copyright declaration, and drops TeX comments. After any change to the paper,
rebuild the SI and the manuscript (see `jmi/README.md`), then run
`python3 jmi/chemrxiv/make_chemrxiv.py` from the repository root. It checks that the title and
abstract below still match `manuscript.tex` and reports how many violet drafts remain.

## Fields

| Field | Enter |
|---|---|
| Content type | Working Paper |
| Keywords | Bayesian optimization; mechanical metamaterials; tensegrity; additive manufacturing; closed-loop experimentation; shock attenuation |
| Categories (up to three main categories and three subcategories; the first is shown on the preprint's page) | Suggested: Materials Science first; Polymer Science; Theoretical and Computational Chemistry, for a machine-learning subcategory if the form offers one. The pick-list could not be read here, so choose the closest. |
| License | CC BY 4.0 |
| Competing interests | None. The paper says: "All authors declared that there are no conflicts of interest." |
| Funding | Brigham Young University Mentored Research Grant program, **[award number: Jeff]** |
| Ethics approvals | Not applicable: no human participants, human data or animals |
| Supplementary weblinks | The repository, <https://github.com/vertical-cloud-lab/tensegrity-optimization>; the archive of its GitHub conversations, <https://doi.org/10.5281/zenodo.25544642>; the software archive, <https://doi.org/10.5281/zenodo.25076912> (v0.1.0, which holds only the main branch) |
| Journal | Submitted to the *Journal of Materials Informatics* **[if it has been, give the date]** |

**Title** (14 words; the same as `manuscript.tex`):

```
Experiment-Driven Bayesian Optimization of the Impact Response of Multi-Material 3D-Printed Tensegrity-Inspired Structures
```

**Abstract** (243 words, under ChemRxiv's limit of 500; the same text as `manuscript.tex`,
with TeX removed; `make_chemrxiv.py` checks that it still matches):

```
Tensegrity-inspired cells, which pair rigid struts with soft tendons, are candidate unit cells for impact-absorbing architected materials, but their transmitted shock is hard to predict by simulation. We report a human-in-the-loop Bayesian optimization campaign in which every evaluation is a physical drop test of a three-strut prism printed in one piece from polylactic acid (PLA) and thermoplastic polyurethane (TPU). A fully Bayesian Gaussian-process surrogate recommended three batches of nine designs after a quasi-random seed batch, and we printed, weighed, and tested each specimen and returned the results to the model. Designs were scored by transmissibility, a ratio of filtered top-to-base peak accelerations, and by a rebound index combining mass and a timing-based rebound fraction, both minimized. Most specimens amplified the peak shock. The model ranked the final batch before testing with a Spearman correlation of 0.82. That batch’s best single print reached a transmissibility of 0.803; three later copies, tested in sessions with instrument faults, read 0.91 to 0.97, so that design’s value is unconfirmed. The dominated hypervolume grew 56% with that print and 35% without it, and the percentage depends strongly on the reference point. Three prints of one batch put print-to-print scatter in transmissibility near 1% once sessions failing a seating or drift check were set aside, and those sessions held every large deviation. High-speed video of 27 specimens suggests that the rebound index mainly tracks stiffness, not energy absorbed. We report the campaign as run, with its data and code.
```

## Authors

In this order, all at the Department of Mechanical Engineering, Brigham Young University,
Provo, UT 84602, USA. Marcus, Audrey and Jinkwan contributed equally, as did Jeff and
Sterling; Jeff and Sterling are the corresponding authors. ChemRxiv needs an ORCID iD only for
the person who submits; it invites the others to link theirs.

| # | Name | E-mail | ORCID |
|---|---|---|---|
| 1 | Marcus E. Madsen | marcus02@byu.edu | 0009-0006-1823-1896 |
| 2 | Audrey K. Christiansen | **[BYU e-mail, pending approval]** | **[Audrey]** |
| 3 | Jinkwan Han | **[BYU e-mail, pending approval]** | **[Jinkwan]** |
| 4 | Justin Bal | **[Justin]** | **[Justin]** |
| 5 | Jeffrey R. Hill | jeff.hill@byu.edu | **[Jeff]** |
| 6 | Sterling G. Baird | sterling.baird@byu.edu | 0000-0002-4491-6876 |

## Before posting

- [ ] arXiv confirms that `submit/8442248` is withdrawn (requested 2026-12-30).
- [ ] All six authors agree to posting and to the CC BY 4.0 license.
- [ ] The violet drafts in the paper are resolved and the PDFs rebuilt.
  `make_chemrxiv.py` reports how many remain.
- [ ] Sterling decides whether to post before or after the JMI submission. Either way, the
  cover letter tells JMI about the plan, and JMI needs the DOI and license once assigned.
- [ ] Sterling decides whether Supplementary Materials 2 should say that the posts it gives
  word for word from people who are not authors (the undergraduate lab members ronnie-guymon
  and timothy-commins) remain their own and are not covered by the CC BY 4.0 license. The
  powder-doser's SI Part 2 says this on its title page; ours does not yet.
