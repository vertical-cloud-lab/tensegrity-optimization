# arXiv metadata for the preprint

Copy each field into the arXiv submission form. Nothing here has been
submitted.

## Title

Experiment-Driven Bayesian Optimization of the Impact Response of Multi-Material 3D-Printed Tensegrity-Inspired Structures

## Authors

In the manuscript's order, in arXiv's "Firstname Lastname, ..." form with
the shared affiliation in parentheses:

```
Marcus E. Madsen (Brigham Young University), Audrey K. Christiansen (Brigham Young University), Jinkwan Han (Brigham Young University), Jeffrey R. Hill (Brigham Young University), Sterling G. Baird (Brigham Young University)
```

The PDF marks M. E. Madsen, A. K. Christiansen and J. Han as equal
contributors, J. R. Hill and S. G. Baird as equal contributors, and Hill
and Baird as corresponding authors (jeff.hill@byu.edu,
sterling.baird@byu.edu). arXiv's author field has no place for these marks.

## Abstract

Plain text, 200 words, 1,445 characters (limit 1,920). It is the
manuscript's abstract with the repository macro written out. Paste it as one
paragraph:

```
Tensegrity-inspired structures of rigid and soft members could cushion impacts, but their transmitted shock is hard to predict by simulation. We report a drop-test-driven Bayesian optimization campaign over three-strut prisms printed in one piece from polylactic acid (PLA) and thermoplastic polyurethane (TPU). The search space has five geometry variables, plus infill and filament settings from the third batch. We scale each candidate to a common mass target before printing, then 3D print and drop-test it repeatedly. We score designs by transmissibility (a ratio of filtered top-to-base peak accelerations) and a mass-weighted rebound index (specimen mass times the square of a timing-based rebound fraction), both minimized. Most specimens amplify the peak shock. Across a quasi-random initial batch and three model-recommended batches (36 specimens), the dominated hypervolume grew 56 percent. Over a third of that gain comes from the final batch's best-predicted design, which lowered transmissibility to 0.803, 10 percent below the best initial-batch specimen, and awaits a re-test. We printed one batch three times to measure repeatability. Excluding sessions that failed a seating or drift check, which produced every large deviation, print-to-print scatter in transmissibility was near 1 percent, so single-print extremes stay provisional. Code and data are available at https://github.com/vertical-cloud-lab/tensegrity-optimization.
```

## Comments

```
28 pages, 6 figures, 4 tables. Supplementary Information (25 pages) is an ancillary file. Code and data: https://github.com/vertical-cloud-lab/tensegrity-optimization
```

## Categories

| Role | Category | Why |
|---|---|---|
| Primary | `physics.app-ph` (Applied Physics) | Its scope names advanced materials and metamaterials, and the paper reports the measured impact response of 3D-printed architected (tensegrity-inspired) cells |
| Cross-list | `cond-mat.mtrl-sci` (Materials Science) | Its scope includes mechanical properties. The paper measures those of an architected, multi-material printed structure and optimizes them by Bayesian optimization over physical experiments |
| Cross-list | `cs.CE` (Computational Engineering, Finance, and Science) | The contribution is an engineering design-optimization workflow (surrogate model, acquisition, batch recommendations), plus the simulation-only benchmark against space-filling baselines |
| Cross-list, optional | `stat.AP` (Applications) | Applied statistics in engineering: a known-variance noise model, replicate prints, intraclass correlation, permutation tests and leave-one-design-out cross-validation |

Not recommended: `cs.LG` or `stat.ML`. The paper applies existing
Bayesian-optimization methods and does not propose a new one, so moderators
may move or drop it.

arXiv asks a first-time submitter to a category for an endorsement. If the
submitting account has no endorsement for `physics.app-ph`, swap the first
two rows: `cond-mat.mtrl-sci` primary, `physics.app-ph` cross-list.

## Licence

**Creative Commons Attribution 4.0 International (CC BY 4.0)**
(<https://creativecommons.org/licenses/by/4.0/>), the authors' choice as of
2026-11-28. On arXiv's licence step, pick the option labelled "CC BY 4.0"
(Creative Commons Attribution), not the arXiv non-exclusive licence this
file named before.

What the choice means:

- Anyone may copy, share and adapt the preprint, its figures and the
  ancillary SI, for any purpose, as long as they credit the authors. The
  authors keep the copyright.
- It cannot be taken back. arXiv says "The license chosen is irrevocable and
  cannot be changed", although "different versions of the work can have
  different licenses"
  ([arXiv, licence help](https://info.arxiv.org/help/license/index.html)).
  Every version posted under CC BY stays under it, whatever a journal later
  does with the published version.
- The submitter certifies that they have the right to grant the licence for
  everything uploaded, the SI included. The photographs were all taken by
  the lab (sources in `figures/photos/README.md` and
  `figures/photos/overview/README.md`). One panel needs confirming before
  posting: the Bayesian-optimization plot in Fig. 1 is cropped from the
  proposal overview (`figures/overview-updated.png`, added 2026-03-14). That
  overview also holds panels taken from other sources (a test panel credited
  to Khatri et al. 2024, a Bambu Lab product image, a published drawing of
  three- to seven-bar tensegrity cells), none of which is in the preprint.
  If the plot was drawn for the proposal, nothing changes. If it comes from
  a published paper or someone else's slides, redraw it (a few lines of
  plotting code) or get permission.
- ASME says only that a preprint is not prior publication and that authors
  "should be careful not to assign copyright during the preprint process"
  ([ASME, Open Access](https://www.asme.org/publications-submissions/journals/information-for-authors/open-access)).
  CC BY assigns no copyright, so JMD stays open. The preprint policies of
  the journals now under consideration are compared in
  [`reviews/2026-11-28-journal-comparison/`](../reviews/2026-11-28-journal-comparison/README.md).
  In short: Digital Discovery (RSC) and the npj journals (Springer Nature)
  accept a preprint under any licence; IEEE (T-ASE, TMECH) accepts arXiv
  preprints but has no rule for CC BY ones, and asks for a notice on the
  preprint at submission; Wiley would rather preprints carry no-reuse
  licences but does not reject them.

## Other fields

- **Journal reference, DOI:** leave empty (not published).
- **Report number, MSC class, ACM class:** leave empty.
- **Files:** upload `tensegrity-bo-arxiv-source.tar.gz` as is. It holds
  `main.tex`, `main.bbl`, the six figures and `anc/supplementary.pdf`.
  arXiv compiles `main.tex` with pdflatex and lists the SI under
  "Ancillary files".
