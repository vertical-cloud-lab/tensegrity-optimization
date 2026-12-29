# Data and code for the JMI version

Written 2026-12-29 for part 3 of the JMI request (PR #76 comment
8196254533). Three files here:

- [`figure-map.md`](figure-map.md): each figure and table of the JMI
  manuscript and Supplementary Materials, with the script and command that
  make it.
- [`environment.yml`](environment.yml): the software environment, pinned
  only where the record states a version, with the evidence for each pin.
- [`coverage.md`](coverage.md): every location the paper depends on, its
  size, and whether Zenodo v0.1.0 and a license file cover it.

## Does the Zenodo archive cover what the paper uses? No.

Zenodo v0.1.0 ([10.5281/zenodo.25076912](https://doi.org/10.5281/zenodo.25076912),
2026-12-11) is the tag `v0.1.0` of the main branch (`d4b653a`). The paper's
code and data live on other branches, so the archive holds almost none of
it:

| The paper uses | Where it lives | In Zenodo v0.1.0 |
|---|---|---|
| Data snapshot, figure and table scripts, generated tables | PR 76 @ `7fce855` | No (only the Figure 3 input CSV and PNG copies of 12 figures) |
| Surrogate re-analysis and cross-validation baselines (Supplementary Figures 5 and 6) | PR 76 @ `7fce855`; full-sampler rerun @ `1e17c3e` | No |
| Bayesian-optimization campaign code, experiment states, predictions, slicer projects, CAD | `claude/issue-98-20260821-0103` @ `65ff978` | No |
| Drop-test pipeline and per-drop session records, replicate records | `copilot/add-drop-test-protocol-again` @ `f6471ad` | No |
| Simulators and the simulation-only campaign | `copilot/explore-simulations-for-tensegrity` @ `94e53a8` | No |
| Video tracking (rebound check, and the second analysis in the SI) | `4e4c0c2`, `dff8299` (no PR) | No |
| Joint study (Supplementary Figure 1) | `copilot/explore-joint-design-for-petg-tpu` @ `2a644f5` | No |
| JMI results check, redrawn Figure 1 panel, graphical abstract | this branch @ `6dcaa96` | No |
| Raw accelerometer captures (about 17 GB) | public BYU Box folders, listed in `box-ids.json` manifests @ `f6471ad` | No |
| High-speed videos (about 56 GB) | BYU Box | No |

What a new Zenodo version needs, in short (details at the end of
[`coverage.md`](coverage.md)):

1. Merge, or tag from main, a tree that holds everything in the table above
   except the raw captures and videos, so `LICENSE` and `CITATION.cff` come
   with it. The lab's release workflow archives a tagged tree as one zip.
2. Deposit the raw captures as a separate Zenodo dataset, zipped per batch
   (Zenodo allows 50 GB and 100 files per record by default); a Box link is
   not a persistent identifier. Decide which videos to deposit.
3. Leave the nine third-party article PDFs in `literature/` out of the
   archive.
4. Then cite the new version DOI in the Data Availability Statement in place
   of the seven commits.

None of this was done in this session: the request was not to publish a
release or a Zenodo record.

## License: a proposal for Sterling

- **Code:** the repository has the MIT license on main since 2026-12-09
  ([PR #146](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/146)),
  but none of the commits the paper cites contains the file. Keep MIT, and
  make sure the archived version contains it.
- **Data, figures and photographs:** MIT is a software license. Propose
  **CC BY 4.0** for them, the same license as the arXiv preprint and as
  JMI's published articles. A short `LICENSE-data` file or a paragraph in
  the README on main would state it.

The manuscript's Data Availability Statement says this, with the proposal
in violet for the authors to confirm.

## Changes made to the manuscript from this check

- Methods said "Ax 0.4 for the early rounds and Ax 0.5.0 from the batch-3
  refit". The record shows Ax 0.5.0 for every fit (PR 102 comments
  5364709143 and 5676579391); the text now says so.
- The Data Availability Statement now states the license scope, pins
  `jmi/results-check/` and `jmi/figures/` at `6dcaa96`, cites `1e17c3e`
  and `dff8299`, and points to the public Box folders instead of saying the
  raw captures are only available on request.

## What was not checked

Python is blocked in this session, so no Python generator was re-run, and
the environment file was not tested by installing it. The gawk results
check and the LaTeX figures were run and reproduce the committed outputs.
The campaign never recorded its numpy, scipy, pandas, pyro-ppl or torch
versions; `environment.yml` says so rather than guessing.
