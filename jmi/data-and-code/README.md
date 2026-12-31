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
| Video tracking behind the rebound check (issue 134, the instrumented vertex re-tracked in December 2026; the first tracking at `4e4c0c2` followed the wrong vertex and is no longer cited) | `dff8299` (no PR) | No |
| Joint study (Supplementary Figure 1) | `copilot/explore-joint-design-for-petg-tpu` @ `2a644f5` | No |
| JMI results check (every script the paper cites: `run.sh`, `batchrho.sh`, `refpoint.py`, `amdjwm.sh`, `video.sh`, `integral.py`, with their outputs), redrawn Figure 1 panel, Supplementary Materials 2, graphical abstract | this branch @ `6a2e11c` (Supplementary Note 18 pins all of `jmi/` there since 2026-12-31; earlier pins were `6dcaa96`, `846eb6b`, `6e4786f`, `fea8fd2` and `4523a3f`) | No |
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
4. Then cite the new version DOI in the Data Availability Statement and in
   Supplementary Note 18 (Data and Code Map), in place of the commits that
   Note 18 lists.

None of this was done in this session: the request was not to publish a
release or a Zenodo record.

## License: decided on 2026-12-30

Sterling decided on [PR #151](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/151):
the MIT license for code and **CC BY 4.0** for data and figures.

- **Code:** the repository has the MIT license on main since 2026-12-09
  ([PR #146](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/146)),
  but none of the commits the paper cites contains the file.
- **Data and figures:** CC BY 4.0, the same license as the planned
  ChemRxiv preprint and as JMI's published articles.
- **In the repository:** `LICENSE` (main's MIT file, byte for byte),
  `LICENSE-data` (CC BY 4.0) and `LICENSES.md` (which files each covers,
  the third-party files that keep their own terms, and the posts and
  quotations by people who are not authors, which the licenses do not
  cover) were added at the
  root of the JMI AI-history branch (PR #151). They reach main when that
  branch is merged. Main's `CITATION.cff` still says `license: MIT`; list
  both licenses there when the files land on main.
- **In the paper:** the Data Availability Statement states both licenses,
  says they apply to every cited commit whether or not it contains the
  license files, and points to `LICENSES.md`. It has no violet text left.

## Changes made to the manuscript from this check

- Methods said "Ax 0.4 for the early rounds and Ax 0.5.0 from the batch-3
  refit". The record shows Ax 0.5.0 for every fit (PR 102 comments
  5364709143 and 5676579391); the text now says so.
- **Since 2026-12-31 the commit pins are in Supplementary Note 18** (Data
  and Code Map), which the Data Availability Statement points to; the
  statement keeps the licenses, the pointer to `LICENSES.md` and where the
  raw captures and videos are. The pins listed next were first made in the
  statement itself.
- The Data Availability Statement then stated the license scope, pinned
  `jmi/results-check/` and `jmi/figures/` at `6dcaa96`, cited `1e17c3e`
  and `dff8299`, and pointed to the public Box folders instead of saying the
  raw captures are only available on request.

## What was not checked

Python is blocked in this session, so no Python generator was re-run, and
the environment file was not tested by installing it. The gawk results
check and the LaTeX figures were run and reproduce the committed outputs.
The campaign never recorded its numpy, scipy, pandas, pyro-ppl or torch
versions; `environment.yml` says so rather than guessing.
