# Code and data coverage of the paper

Written 2026-12-29 for the Journal of Materials Informatics (JMI) adaptation
of the arXiv draft (`arxiv/main.tex`; submitted 2026-11-28, never announced,
withdrawal requested 2026-12-30) and its Supplementary Information
(`manuscript/supplementary.tex`). For each code or data location the paper
depends on: where it lives, its size, whether Zenodo v0.1.0 holds it, and
whether a LICENSE file covers it. The figure-by-figure view is in
`figure-map.md`; software versions, each with its evidence, are in
`environment.yml`.

Method. Sizes are sums of blob sizes in the commit's tree, read from the
GitHub `git/trees` API (no file contents downloaded); 1 MB is 10^6 bytes.
"LICENSE" means a `LICENSE`, `LICENCE` or `COPYING` file anywhere in that
commit's tree. Every commit below resolves in a blobless mirror of all
branches, except those on `claude/jmi-submission-20261229`, which were read
from the checkout. Each commit is the tip of the branch named, except
`7fce855` (PR 76's tip is `7df1f9f`, with no change to the files used here),
`1e17c3e` and `b608e40` (tips given in their rows), and the main commits,
which are named by when a file was added.

## Zenodo v0.1.0 in brief

Tag `v0.1.0` = main `d4b653a` (published 2026-12-11, MIT, DOI
10.5281/zenodo.25076912, concept DOI 10.5281/zenodo.25076911): 107 files,
196.4 MB. It has no `bo/`, `manuscript/`, `analysis/`, `data/`,
`simulations/` or `cad/`, and its `scripts/` holds only
`push_new_branch.sh` and `refresh_github_app_token.py`. What it does hold
that touches the paper:

- `57vqhX_Signal41.csv` to `57vqhX_Signal60.csv` at the root. Signal 50 is the
  input of Fig. 3, byte-identical to `manuscript/data/57vqhX_Signal50.csv`.
  Seven zip files of TP4 captures uploaded 2026-07-20 to 2026-07-30 (pre-campaign
  sessions) sit beside them.
- `figures/overview-updated.png`, the source of the arXiv version's Fig. 1 BO
  panel, which the JMI draft replaces.
- `docs/static/images/`: PNG or JPG renderings of 12 paper figures (all six
  main-text figures and SI Figs. S2 to S7), byte-identical to the files at
  `7fce855`, and `docs/index.html`, which retypes Table 1. No table, script or
  input data.
- `LICENSE` (MIT) and `CITATION.cff`.

It also holds files unrelated to the paper: grant and abstract PDFs, CVs, and
nine published article PDFs from other publishers in `literature/`, which the
root MIT license cannot license.

## Locations the paper depends on

"Cited" means the Data Availability Statement of `arxiv/main.tex` names the
commit. In the JMI version the commits are listed in Supplementary Note 18
(Data and Code Map), to which its Data Availability Statement points.

| Content | Path | Branch @ commit | Size | Cited | In Zenodo v0.1.0 | LICENSE at commit |
|---|---|---|---|---|---|---|
| Data snapshot behind every table and figure | `manuscript/data/` | `copilot/vertical-cloud-labtensegrity-optimization` (PR 76) @ `7fce855` | 198 files, 4.9 MB (of which `sim/` 151 files, 2.7 MB; `video-check/` 4 files, from the first video tracking, which followed the wrong vertex; since 2026-12-30 the paper uses `dff8299` instead) | Yes | No (only `57vqhX_Signal50.csv`, at the root) | No |
| Generated LaTeX tables | `manuscript/tables/` | PR 76 @ `7fce855` | 3 files, 5.8 kB | Yes | No | No |
| Figure and table scripts | `scripts/figures/`, `scripts/analysis/`, `Makefile` figure targets | PR 76 @ `7fce855` | 21 files, 0.19 MB; 2 files, 0.05 MB | Yes | No (main's `Makefile` builds only the proposal) | No |
| Surrogate re-analysis and LOGO-CV baselines (SI Figs. S5, S6) | `analysis/bo-review/`, `analysis/logocv-baselines/` | PR 76 @ `7fce855` | 701 files, 9.4 MB; 408 files, 32.1 MB | Yes | No (PNG copies of the two figures only) | No |
| Figure outputs, photo crops, TikZ source of Fig. 1 | `figures/` | PR 76 @ `7fce855` | 81 files, 26.6 MB | Yes | Partly (12 renderings in `docs/static/images/`, `figures/overview-updated.png`) | No |
| Prespecified objective review and other agent records | `edison-trajectories/bo-objectives-review/` (whole folder `edison-trajectories/`) | PR 76 @ `7fce855` | 7 files, 0.9 MB (88 files, 23.0 MB) | Yes (via `AI-USE.md`) | No | No |
| AI-tool inventory | `manuscript/AI-USE.md` | PR 76 @ `7fce855` | 11 kB | Yes | No | No |
| Manuscript and SI sources | `manuscript/*.tex`, `manuscript/references.bib` | PR 76 @ `7fce855` | `manuscript/` total 219 files, 28.3 MB | Yes | No | No |
| arXiv build | `arxiv/` | PR 76 tip @ `7df1f9f` (not at `7fce855`) | 17 files, 10.3 MB | No | No | No |
| BO campaign: code, experiment state per round, suggestions, archived predictions, print keys, per-drop metrics | `bo/` (11 `.py` files, 0.42 MB; 75 top-level CSV, JSON and MD files, 2.2 MB) | `claude/issue-98-20260821-0103` (PR 102) @ `65ff978` | 274 files, 201.4 MB | Yes | No | No |
| Slicer projects: the seed batch and batch 2 as printed; batches 3 and 4, the third batch-3 print and the replicate plates as generated (their projects as printed were not archived) | `bo/slices/*.3mf`, `bo/replicate-study/*.3mf` | PR 102 @ `65ff978` | 5 files, 27.5 MB; 2 files, 10.0 MB | Yes | No | No |
| Per-specimen print geometry | `bo/per-specimen-stls/` | PR 102 @ `65ff978` | 54 files, 63.3 MB | Yes | No | No |
| Campaign figures (round by round) | `bo/figures/` | PR 102 @ `65ff978` | 87 files, 69.7 MB | Yes | No | No |
| Parametric CAD of the T3 prism | `cad/t3-prism/` | PR 102 @ `65ff978` | 3 files, 54 kB | Yes | No | No |
| Campaign with the I_reb objective, batch-5 regeneration (source of `t3-prism-bo-front-evolution-me2.csv`; used by `analysis/bo-review/regenerate_batch5.py`) | `bo/` | `claude/me2-objective-bo-20261029` @ `f66c363` (contains `65ff978`) | 282 files, 203.4 MB | No | No | No |
| Drop-test processing pipeline | `scripts/analysis/drop_test_*.py` (campaign: `drop_test_campaign_analysis.py` and the check-in scripts) | `copilot/add-drop-test-protocol-again` (PR 86) @ `f6471ad` | 53 files, 0.96 MB | Yes | No | No |
| Campaign session records: TP4 series tables, per-drop metrics, Box manifests, check-in write-ups | `data/drop-tests/{sobol-campaign,r2d2-checkin,drran-checkin,2dran-checkin,corny-checkin,dran3-checkin,1sne-checkin}/` | PR 86 @ `f6471ad` | 350 files, 39.3 MB | Yes | No | No |
| Rig characterization and pre-campaign drop studies (SI drop-tower section, Fig. 3 specimen) | rest of `data/drop-tests/` (largest: `500drops-nobot/` 948 MB, `500drops/` 782 MB, `print-defects/` 273 MB) | PR 86 @ `f6471ad` | `data/drop-tests/` total 2,287 files, 5,019.8 MB | Yes (same commit) | No (seven July 2026 zips and the 57vqhX signals at the root are related raw captures) | No |
| Simulators and the simulation-only campaign | `simulations/` (39 `.py` files, 0.64 MB; `outputs/bo_contrast/` 104 files, 4.8 MB) | `copilot/explore-simulations-for-tensegrity` (PR 33) @ `94e53a8` | 980 files, 97.7 MB | Yes | No | No |
| LOGO-CV full-NUTS rerun (top row of SI Fig. S6) and its driver | `analysis/cv-signal-audit/` (`data/full-nuts-rerun/` 5 files, 0.85 MB) | `claude/cv-signal-audit-20260922` (PR 111) @ `1e17c3e` (tip `6964ac2`) | 28 files, 1.6 MB | No | No | No |
| First video tracking (rounds 1 to 3, 2026-11-16; followed the wrong vertex, no longer cited since 2026-12-30) | `analysis/issue-134-video-velocity/` (7 `.py` files, 70 kB; `results/` 0.6 MB) | `claude/issue-134-20261116-1959` (no PR) @ `4e4c0c2` | 264 files, 5.1 MB | No (cited until 2026-12-30) | No | No at `4e4c0c2`; yes on the descendants `claude/issue-134-20261215-2311` and `claude/issue-134-20261228-2039`, which merged main |
| Video tracking behind the rebound check (rounds 4 to 7: the instrumented vertex re-tracked on 2026-12-05, its peak rebound speed, the center of mass); `jmi/results-check/video.sh` recomputes the quoted numbers | `analysis/issue-134-video-velocity/` (18 `.py` files, 0.25 MB) | `claude/issue-134-20261228-2039` (no PR) @ `dff8299` (contains `4e4c0c2`) | 539 files, 48.4 MB | Yes (since 2026-12-30) | No | Yes |
| Joint-design study and the SI Fig. S1 generator | `cad/joint-design/` (41 `.scad` and `.sh` files, 58 kB) | `copilot/explore-joint-design-for-petg-tpu` (PR 39) @ `2a644f5` | 115 files, 26.3 MB | Yes | No | No |
| Fig. 3 raw capture | `57vqhX_Signal50.csv` (root) | main (added 2026-07-30, `5f59e18`) | 1.9 MB | Indirectly (copy in `manuscript/data/`) | Yes | Yes (main) |
| arXiv Fig. 1 BO panel source (replaced in the JMI draft) | `figures/overview-updated.png` | main, added `e50d1b8`, last changed `fe1ba28` (both 2026-03-14) | 5.3 MB | No | Yes | Yes (main) |
| JMI results check | `jmi/results-check/` | `claude/jmi-submission-20261229` @ `b608e40` (unchanged at tip `2097cbb`) | 7 files, 18 kB | No | No | No |
| JMI Fig. 1 layout and redrawn BO panel | `jmi/figures/` (`bo-panel.awk`, `bo-panel.tex`, two `.dat` files, `bo-panel-next.tex`, `overview-loop.tex` and the two PDFs) | `claude/jmi-submission-20261229` @ `2097cbb` | 8 files, 0.8 MB | No | No | No |

## Outside git

| Content | Where | Size | In Zenodo v0.1.0 |
|---|---|---|---|
| Raw TP4 accelerometer captures (Signal CSVs) of every campaign session | Public BYU Box shares, 57 session manifests (`raw/*/box-ids.json`) in the seven campaign folders of `data/drop-tests/` @ `f6471ad`, fetched by `scripts/fetch_box_shared_folder.py` | About 17 GB by the check-in READMEs (seed 8.4, batch 2 0.4, batch 3 1.7, 2dran 1.7, batch 4 1.7, dran3 1.7, 1sne 1.6 GB) | No |
| High-speed videos (959 fps) | BYU Box, 5 manifests (`video/box-ids.json`) in the same folders | About 56 GB (drran 11.5, 2dran 7.9, corny 7.5, dran3 14.7, 1sne 14.6 GB) | No |
| Print timelapse video (SI Fig. S2, one Fig. 1 panel) | YouTube `EmCLms7-Bd8` | one 15.7 s clip | No |
| Full-size photographs (Fig. 2c, SI Fig. S4, Fig. 1 panels) | Attachments of issue 98, PR 35 and PR 102 comments; slide 23 of the group IDETC deck | not measured | No (downscaled Fig. 1 and 2 sources are in `figures/photos/overview-src/` @ `7fce855`) |
| Requests, agent replies and reviews that `AI-USE.md` indexes | GitHub issue and PR threads | 1,685 conversation comments | No |

The arXiv draft's Data Availability Statement names the videos as not
public, but not the raw accelerometer captures: the per-drop records it
cites at `f6471ad` are the series tables and metrics, while the waveforms
they were computed from are only on Box. The JMI statement names both (the
public Box folders for the captures, the videos on request), and
Supplementary Note 18 cites the per-drop records and the Box manifests at
`f6471ad`.

## License coverage

- `LICENSE` (MIT, "Copyright (c) 2026 Vertical Cloud Lab @ BYU") entered main
  in `38e1641` (PR 146, 2026-12-09). Besides main, only five branches carry
  it, all because they merged main afterwards: `claude/issue-115-20261218-1944`,
  `claude/issue-115-20261219-2107`, `claude/issue-115-20261220-0122`,
  `claude/issue-134-20261215-2311` and `claude/issue-134-20261228-2039`.
- None of the cited commits (`7fce855`, `65ff978`, `f6471ad`, `94e53a8`,
  `4e4c0c2`, `2a644f5`) has a LICENSE file, nor do `7df1f9f`, `f66c363`,
  `1e17c3e` or `6964ac2`. A reader who follows the paper's commit links finds
  code and data with no stated terms.
- MIT is a software license. Whether it is meant to cover the measurement
  data, photographs and videos as well is for the authors to decide and state;
  the arXiv draft was submitted under CC BY 4.0.
- **Decided on 2026-12-30** (PR #151): MIT for code, CC BY 4.0 for data and
  figures. `LICENSE`, `LICENSE-data` and `LICENSES.md` were added at the root
  of the JMI AI-history branch, and the JMI Data Availability Statement says
  the terms apply to every commit the paper cites (the commits are listed in
  Supplementary Note 18).

## Statements to revisit

In the Data Availability Statement of `arxiv/main.tex` (now out of date):

- "The repository has no license file": main has had one since 2026-12-09,
  but none of the commits the statement cites contains it.
- "There is no versioned archive with a DOI yet": v0.1.0 has DOI
  10.5281/zenodo.25076912, but it contains none of the paper's code or data,
  so citing it as the data archive would be wrong until a new version exists.

**Done on 2026-12-29, after this file was written:** the JMI statement now
states the license scope and proposes CC BY 4.0 for data, pins
`jmi/results-check/` and `jmi/figures/` at `6dcaa96`, cites `dff8299`
and `1e17c3e`, and points to the public Box folders for the raw
captures; the JMI Methods now say Ax 0.5.0 for every fit. The arXiv
files are left as submitted. **Since 2026-12-31** the commit list is
Supplementary Note 18 (Data and Code Map), and the statement points to it.

In "Availability of data and materials" of the JMI draft
(`jmi/manuscript.tex` L1719 to L1759 @ `2097cbb`):

- "public in the GitHub repository ... under the MIT license": only main
  carries the LICENSE file. None of the six cited commits has it, and neither
  does `claude/jmi-submission-20261229` (tip `2097cbb`).
- `jmi/results-check/` is cited by branch name; `b608e40` (unchanged at
  `2097cbb`) would pin it.
- The SI's second video analysis rests on `dff8299`, which the list does not
  cite (it cites `4e4c0c2`). **Done on 2026-12-30:** every video number now
  comes from `dff8299`, the only video commit cited, and
  `jmi/results-check/video.sh` recomputes them.
- The raw drop-tower waveforms are "available from the corresponding authors
  on request", while the repository's manifests point to public BYU Box
  shares; the statement and the manifests should agree.

In the Methods of both versions (`arxiv/main.tex` L713, `jmi/manuscript.tex`
L829): "Ax 0.4 for the early rounds and Ax 0.5.0 from the batch-3 refit".
No record supports Ax 0.4 for any SAASBO fit; the evidence is in the
`ax-platform` entry of `environment.yml`.

## What an updated Zenodo version would need

The lab's workflow (`.github/workflows/zenodo-release.yml` on main) archives a
published GitHub release of a tag as one zip, so everything below has to be
in the tagged tree, which in practice means merging it into main (or tagging
a release commit made from main, so `LICENSE` and `CITATION.cff` come with
it).

1. **Everything that regenerates the figures and tables**, from `7fce855`:
   `manuscript/data/`, `manuscript/tables/`, `scripts/figures/`,
   `scripts/analysis/`, `analysis/bo-review/`, `analysis/logocv-baselines/`,
   `figures/` and the `Makefile` figure targets (about 73 MB together), plus
   `cad/joint-design/render.sh` and the joint `.scad` files from `2a644f5`
   for SI Fig. S1, and for the JMI version `jmi/figures/` (the redrawn BO
   panel and its gawk and pgfplots code) and `jmi/results-check/` from
   `2097cbb`.
2. **The code and records that Supplementary Note 18 cites on other branches:** `bo/` and
   `cad/t3-prism/` from `65ff978` (201 MB; or `f66c363`, which adds the I_reb
   objective); the drop-test pipeline and the seven campaign check-in folders
   from `f6471ad` (40 MB); `simulations/` from `94e53a8` (98 MB, or about
   6 MB for the code, the write-ups and `outputs/bo_contrast/`);
   `analysis/issue-134-video-velocity/` from `dff8299` (48 MB; the first
   tracking at `4e4c0c2` is no longer cited);
   `analysis/cv-signal-audit/` from `1e17c3e` (1.6 MB), which SI Fig. S6
   depends on and Supplementary Note 18 cites; `edison-trajectories/bo-objectives-review/`
   and `manuscript/AI-USE.md`.
3. **A decision on the rest of `data/drop-tests/` (5.0 GB):** needed only to
   reproduce the rig characterization in the SI; large for a code archive.
4. **The environment:** `environment.yml` from this folder, which records two
   environments (Ax 0.5.0 with BoTorch 0.13, and BoFire 0.5.0 with BoTorch
   0.18), and a note that the campaign's own numpy, scipy, pandas, pyro-ppl
   and torch versions were never recorded.
5. **Raw data that is not in git:** the raw TP4 captures (about 17 GB) as a
   separate Zenodo dataset, zipped per batch (Zenodo's default limit is 50 GB
   and 100 files per record), since a Box shared link is not a persistent
   identifier; and a decision on the videos (about 56 GB, over one record's
   default limit), for example only the clips the rebound check used, with
   the rest named as available on request.
6. **Terms:** `LICENSE` in the tagged tree, a stated license for the data and
   photographs, and the nine third-party article PDFs in `literature/` left
   out of the archive (for example with `export-ignore` in `.gitattributes`,
   if the workflow archives GitHub's source zip).
7. **The paper:** a Data Availability Statement and a Supplementary Note 18
   that cite the new version DOI (and the concept DOI) instead of the commits, and that names where the raw
   captures and videos are.
