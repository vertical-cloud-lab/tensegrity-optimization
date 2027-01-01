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
| Funding | Brigham Young University (Crossref Funder ID 10.13039/100006756), Mentored Research Grant awarded to J. R. Hill and S. G. Baird; the award notice gives no award number, so leave that field empty |
| Ethics approvals | Not applicable: no human participants, human data or animals |
| Supplementary weblinks | The repository, <https://github.com/vertical-cloud-lab/tensegrity-optimization>; the archive of its GitHub conversations, <https://doi.org/10.5281/zenodo.25544642>; the software archive, <https://doi.org/10.5281/zenodo.25076912> (v0.1.0, which holds only the main branch) |
| Journal | Submitted to the *Journal of Materials Informatics* on 2026-12-31 |

**Title** (14 words; the same as `manuscript.tex`):

```
Experiment-Driven Bayesian Optimization of the Impact Response of Multi-Material 3D-Printed Tensegrity-Inspired Structures
```

**Abstract** (206 words, under ChemRxiv's limit of 500; the same text as `manuscript.tex`,
with TeX removed; `make_chemrxiv.py` checks that it still matches):

```
A planetary lander has to protect its payload from the shock of touchdown, and every gram of protection takes the place of payload. Lightweight structures of stiff struts and soft cables are promising shock absorbers, but a poorly chosen geometry can amplify a shock instead of reducing it, and their impact response is difficult to model. We therefore searched for good designs through physical experiments, using human-in-the-loop Bayesian optimization of 3D-printed tensegrity-inspired prisms. In each of three cycles, a Gaussian-process model recommended nine designs, and we printed them in polylactic acid and thermoplastic polyurethane, drop-tested them, and returned the results to the model. The model balanced two objectives: transmissibility, which is the peak acceleration at the top of the prism relative to that at its base, and a mass-weighted rebound index. For the final batch, the model correctly predicted, before printing, which four of the nine designs would reduce the shock. All four are wide, high-twist prisms with thin cables, and the best single print cut the peak acceleration by 20% (a transmissibility of 0.803). The full provenance of the research is public at https://github.com/vertical-cloud-lab/tensegrity-optimization, including the code, data, AI prompts, and team discussions, with each figure and table traced to the commit that holds it.
```

## Authors

In this order, all at the Department of Mechanical Engineering, Brigham Young University,
Provo, UT 84602, USA. Marcus, Audrey and Jinkwan contributed equally; Jeff and Sterling are
the corresponding authors. ChemRxiv needs an ORCID iD only for
the person who submits; it invites the others to link theirs.

| # | Name | E-mail | ORCID |
|---|---|---|---|
| 1 | Marcus E. Madsen | marcus02@byu.edu | 0009-0006-1823-1896 |
| 2 | Audrey K. Christiansen | yerdua95@byu.edu | 0009-0000-3334-5441 |
| 3 | Jinkwan Han | ctrhjk@byu.edu | 0009-0007-6630-0654 |
| 4 | Justin Bal | his BYU e-mail (Sterling has it) | 0009-0001-4300-1535 |
| 5 | Jeffrey R. Hill | jeff.hill@byu.edu | 0000-0001-8427-0494 |
| 6 | Sterling G. Baird | sterling.baird@byu.edu | 0000-0002-4491-6876 |

## Before posting

- [ ] arXiv confirms that `submit/8442248` is withdrawn (requested 2026-12-30).
- [ ] All six authors agree to posting and to the CC BY 4.0 license.
- [ ] The violet drafts in the paper are resolved and the PDFs rebuilt.
  `make_chemrxiv.py` reports how many remain.
- [x] The paper went to JMI on 2026-12-31, before any preprint was posted. The cover letter
  tells JMI about the plan, and JMI needs the DOI and license once assigned.
