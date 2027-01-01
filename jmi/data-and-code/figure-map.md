# Figure and table map for the JMI version

Each figure and table of [`../manuscript.tex`](../manuscript.tex) and
[`../supplementary.tex`](../supplementary.tex), in JMI numbering, with the
code that makes it. Commits are on this repository; "PR 76 @ `7fce855`" is
the branch `copilot/vertical-cloud-labtensegrity-optimization` at the commit
that Supplementary Note 18 (Data and Code Map) cites, and `make` targets are in that
commit's `Makefile`. The software versions are in
[`environment.yml`](environment.yml).

Python is blocked in the session that wrote this file (2026-12-29), so the
Python generators were **not re-run here**; the map records where each one is
and what it reads. The gawk and LaTeX steps for the JMI additions were run
and reproduce the committed outputs.

## Main text

| JMI | Label | arXiv | Generator | How to run |
|---|---|---|---|---|
| Figure 1 | `fig:overview` | Fig. 1 | Layout `jmi/figures/overview-loop.tex`; Design panel `jmi/figures/bo-panel.awk` (gawk, synthetic GP and expected improvement) and `bo-panel.tex` (pgfplots), this branch @ `6a2e11c`. Photo crops: `scripts/figures/build_overview_photos.py`, PR 76 @ `7fce855` | `cd jmi/figures && gawk -f bo-panel.awk && pdflatex bo-panel && pdflatex overview-loop` |
| Figure 2 | `fig:design-space` | Fig. 2 | `scripts/figures/build_design_space_figure.py`, PR 76 @ `7fce855` | `make figure-design-space` |
| Figure 3 | `fig:transmissibility-trace` | Fig. 3 | `scripts/figures/build_transmissibility_trace_figure.py`, PR 76 @ `7fce855` | run the script (no `make` target) |
| Figure 4 | `fig:front-evolution` | Fig. 4 | `scripts/figures/build_front_evolution_figure.py`, PR 76 @ `7fce855` | `make figure-front-evolution` |
| Figure 5 | `fig:batch4-pred-vs-meas` | Fig. 5 | `scripts/figures/build_batch4_pred_vs_meas_figure.py`, PR 76 @ `7fce855` | `make figure-batch4` |
| Figure 6 | `fig:three-print` | Fig. 6 | `scripts/figures/round3_three_print_analysis.py`, PR 76 @ `7fce855` | `make figure-three-print` |
| Table 1 | `tab:design-vars` | Table 1 | Hand-typed; check against `SHAPE_PARAMETERS` and `PROCESS_SPECS` in `bo/t3_prism_bo_campaign.py` @ `65ff978` | none |
| Table 2 | `tab:seed-results` | Table 2 | Hand-typed; check against `manuscript/data/t3-prism-bo-batch-drop-results.csv`, `t3-prism-bo-batch-print-key.csv` and `t3-prism-rebound-index-numbers.json` @ `7fce855` | none |
| Table 3 | `tab:batch-results` | Table 3 | `scripts/figures/build_batch_results_table.py` (standard library only), PR 76 @ `7fce855`; writes `manuscript/tables/batch-results.tex` | run the script |
| Table 4 | `tab:hv` | new | `jmi/results-check/run.sh` (gawk: `hv.awk`, `hv_scenarios.awk`) on `manuscript/data/pareto_rebound_index_variants_articles.csv`, this branch @ `6a2e11c`; the LaTeX is typed from `results.txt` | `jmi/results-check/run.sh > jmi/results-check/results.txt` |
| Table 5 | `tab:copies` | new | Hand-typed from `data/drop-tests/1sne-checkin/` (`README.md`, `ch5-fault-and-replicates.md`) @ `f6471ad`, written there by `scripts/analysis/drop_test_1sne_checkin_analysis.py` and `drop_test_1sne_ch5_replicates_analysis.py`; the 0.895 and 0.904 readings and the hypervolume columns are in `jmi/results-check/` | none |
| Table 6 | `tab:sim-campaign` | Table 4 | `scripts/figures/sim_campaign_tables.py`, PR 76 @ `7fce855`, from `manuscript/data/sim/` (copies of `simulations/outputs/` @ `94e53a8`) | `make sim` |

## Supplementary Materials

| JMI | Label | arXiv | Generator | How to run |
|---|---|---|---|---|
| Supplementary Table 1 | `tab:si-novelty` | Table S1 | Hand-typed literature comparison | none |
| Supplementary Figure 1 | `fig:si-joints` | Fig. S1 | `cad/joint-design/render.sh` (OpenSCAD, ImageMagick) @ `2a644f5` | run the script |
| Supplementary Figure 2 | `fig:si-print-timelapse` | Fig. S2 | `scripts/figures/build_print_timelapse_figure.py`, PR 76 @ `7fce855` (needs the timelapse video, YouTube `EmCLms7-Bd8`) | run the script |
| Supplementary Table 2 | `tab:si-print-params` | Table S2 | Transcribed from the slicer projects in `bo/slices/` @ `65ff978` and `manuscript/data/t3-prism-slicer-process-settings.csv` | none |
| Supplementary Table 3 | `tab:si-printkey` | Table S3 | Hand-typed from `manuscript/data/t3-prism-bo-batch-print-key.csv` | none |
| Supplementary Table 4 | `tab:si-printkey-r2` | Table S4 | Hand-typed from `manuscript/data/t3-prism-bo-round{1,3,4}-print-key.csv` | none |
| Supplementary Figure 3 | `fig:si-seed-designs` | Fig. S3 | `scripts/figures/build_seed_designs_figure.py`, PR 76 @ `7fce855` | `make figure-seed-designs` |
| Supplementary Table 5 | `tab:si-processing` | Table S5 | Hand-typed from the constants of `scripts/analysis/drop_test_campaign_analysis.py` @ `f6471ad` | none |
| Supplementary Table 6 | `tab:si-plate1` | new | Hand-typed from `data/drop-tests/1sne-checkin/` @ `f6471ad` (as Table 5) | none |
| Supplementary Figure 4 | `fig:si-replicate-specimens` | Fig. S4 | `scripts/figures/build_replicate_photo_panel.py`, PR 76 @ `7fce855` (fetches the issue 98 photos with `gh api`) | run the script with `python -P` |
| Supplementary Table 7 | `tab:si-hv-reference` | new | `jmi/results-check/run.sh` @ `6a2e11c` (reference-point section of `results.txt`) | as Table 3 |
| Supplementary Table 8 | `tab:si-round3-repeatability` | Table S6 | Hand-typed from `manuscript/data/t3-prism-bo-round3-three-print.csv` and `-stats.json` (written by the Figure 6 script) | none |
| Supplementary Figure 5 | `fig:si-importance` | Fig. S5 | `analysis/bo-review/plot_fixes.py`, PR 76 @ `7fce855`; fits in the second environment of `environment.yml` (BoTorch 0.18.1) | `make figure-si-surrogate` |
| Supplementary Figure 6 | `fig:si-logocv` | Fig. S6 | `analysis/bo-review/plot_fixes.py`, PR 76 @ `7fce855`; top-row data copied from `analysis/cv-signal-audit/data/full-nuts-rerun/` @ `1e17c3e` | `make figure-si-surrogate` |
| Supplementary Table 9 | `tab:si-sim-campaign` | Table S7 | `scripts/figures/sim_campaign_tables.py`, PR 76 @ `7fce855` | `make sim` |
| Supplementary Figure 7 | `fig:si-sim-campaign` | Fig. S7 | `scripts/figures/sim_campaign_tables.py`, PR 76 @ `7fce855` | `make sim` |
| Supplementary Table 10 | `tab:si-integral` | (new) | Hand-typed from `jmi/results-check/integral.txt`, which `integral.py` computes from `analysis/issue-134-video-velocity/results/round8_*.csv` @ `bf42428` | `python3 jmi/results-check/integral.py > jmi/results-check/integral.txt` |
| Supplementary Figure 8 | `fig:si-integral` | (new) | `jmi/results-check/integral.py` (writes `jmi/figures/si-integral-fronts.pdf`) @ `6a2e11c`, from `bf42428` | same command |

The video check (Sections 2.3, 3.6 and 3.7 and Supplementary Note 8) has no
figure or table. `jmi/results-check/video.sh` recomputes its numbers from
`analysis/issue-134-video-velocity/results/round6_*.csv`,
`tip_rise_after_impact_per_clip.csv`, `round7_com_per_clip.csv` and, for the
interim 20 ms-window measure, `round4_window_5_25ms/specimen_summary.csv` @
`dff8299`; the output is `jmi/results-check/video.txt`.

## Graphical abstract and the Word copy

| Output | Generator | How to run |
|---|---|---|
| `jmi/graphical-abstract/graphical-abstract.png` | `jmi/graphical-abstract/graphical-abstract.tex` (TikZ and pgfplots, our photos, values from Table 5) | `pdflatex graphical-abstract && pdftoppm -r 300 -png -singlefile graphical-abstract.pdf graphical-abstract` |
| `jmi/manuscript.docx` | `jmi/tools/build_docx.sh` (pandoc 3.7 with `jmi/tools/jmi.csl`) | see the script header |

---

# Detail, in the arXiv numbering

What follows was written by an agent session on 2026-12-29 against the
arXiv version, with the inputs of every generator, the last commit that
changed it and whether Zenodo v0.1.0 holds it. arXiv Table 3 is JMI Table 3,
arXiv Table 4 is JMI Table 6, and arXiv Tables S6 and S7 are JMI
Supplementary Tables 8 and 9; the figures keep their numbers.

### Conventions

- **PR 76 branch** is `copilot/vertical-cloud-labtensegrity-optimization`.
  Every figure and table generator in the paper except the joint montages sits
  on it at `7fce855`, the commit Supplementary Note 18 cites.
  Nothing under `scripts/`, `analysis/`, `figures/`, `manuscript/data/` or
  `manuscript/tables/` changes between `7fce855` and the branch tip `7df1f9f`,
  or on `claude/jmi-submission-20261229` (tip `2097cbb`), so the same files
  are there too. The `Makefile` gains only an `arxiv` target (`d3a53c5`).
- **Last change** is the last commit that touched the script in the history
  of `7fce855`. Each committed output was last written in the same commit as
  its own script, except the joint montages (copied, see Fig. S1). The shared
  helper `scripts/figures/campaign_data.py` changed once more afterwards
  (`8ba5f87`, 2026-10-29, adding I_reb) without Figs. 2, 5 and S3 being
  redrawn; they plot E_reb or geometry only, but a rerun should confirm the
  committed files are unchanged.
- **Zenodo v0.1.0** is tag `v0.1.0` = main `d4b653a`
  (DOI 10.5281/zenodo.25076912). It holds none of the generators below and
  none of their inputs, with two exceptions: `57vqhX_Signal50.csv` at the
  repository root (byte-identical to `manuscript/data/57vqhX_Signal50.csv`,
  the input of Fig. 3) and `figures/overview-updated.png` (the source of the
  Fig. 1 BO panel). It does hold PNG or JPG renderings of 12 of the figures in
  `docs/static/images/` (project page), each byte-identical to the PNG the
  same script wrote at `7fce855`, and `docs/index.html` retypes Table 1.
- Every matplotlib output at `7fce855` embeds "Matplotlib v3.11.2" in its
  metadata; `figures/overview-loop.pdf` embeds pdfTeX 1.40.25 (TeX Live 2023).
- All `manuscript/data/` paths below are snapshots. Where each file was copied
  from (branch, commit, original path) is recorded file by file in
  `manuscript/data/README.md` and `figures/sim/README.md` at `7fce855`.

### Main text

| No. | Label | Caption starts | Included file | Generator, branch @ commit (last change) | Inputs | In Zenodo v0.1.0 |
|---|---|---|---|---|---|---|
| Fig. 1 | `fig:overview` | "Closed-loop, experiment-driven design framework." | `figures/overview-loop.pdf` | `figures/overview-loop.tex`, a hand-written TikZ layout compiled with pdflatex (`make figure-overview`), PR 76 @ `7fce855` (`5017746`). Panels: `scripts/figures/build_overview_photos.py` (crops, `c528c99`) and `scripts/figures/build_design_space_figure.py` (Initialize drawing, `5017746`). BO panel `figures/photos/overview/design-bo-panel.png`: **replaced** (no generator found; the JMI draft redraws it, see "No generator found") | `figures/photos/overview-src/` (six downscaled photos and renders, sources listed in `figures/photos/overview/README.md`: PR 35 and PR 102 comment attachments, a frame of YouTube `EmCLms7-Bd8`, `bo/t3-prism-bo-round4-plate.png` @ `9fba359` on `claude/issue-98-20260821-0103`, slide 23 of the group IDETC deck); `figures/overview-updated.png` (BO panel source) | PNG rendering and `figures/overview-updated.png` only |
| Table 1 | `tab:design-vars` | "Design variables of the T3-prism campaign as the BO code implements them." | inline tabular | none (hand-typed) | Bounds as defined in `SHAPE_PARAMETERS` and `PROCESS_SPECS`, `bo/t3_prism_bo_campaign.py` lines 267 to 361 @ `65ff978` (`claude/issue-98-20260821-0103`, PR 102) | No (retyped in `docs/index.html`) |
| Fig. 2 | `fig:design-space` | "Design space of the T3-prism campaign." | `figures/design-space.pdf` | `scripts/figures/build_design_space_figure.py` (`5017746`) with `campaign_data.py` (`8ba5f87`) and `t3_prism_render.py` (`5add968`), PR 76 @ `7fce855`; `make figure-design-space` | `manuscript/data/t3-prism-bo-{batch,round1,round3,round4}-drop-results.csv`, `t3-prism-bo-{batch,round1,round3,round4}-print-key.csv`; `figures/photos/corny7-asprinted.jpg` (cropped by `build_overview_photos.py` from `figures/photos/overview-src/corny7-asprinted.jpg`, issue 98 comment 5637649574) | PNG rendering only |
| Fig. 3 | `fig:transmissibility-trace` | "Base-plate input and top-vertex response for one commissioning drop" | `figures/analysis/transmissibility-trace-57vqhX-drop50.pdf` | `scripts/figures/build_transmissibility_trace_figure.py` (`2a8c7c9`), PR 76 @ `7fce855`; no Makefile target | `manuscript/data/57vqhX_Signal50.csv` (TP4 export, event 50 of session "57vqhX 60 in - 4 felt 1 crdbrd", 2026-07-28; same blob as `57vqhX_Signal50.csv` at the root of main) | Input CSV and PNG rendering; script no |
| Fig. 4 | `fig:front-evolution` | "Measured objective space and front evolution across the four batches." | `figures/bo/t3-prism-bo-front-evolution.pdf` | `scripts/figures/build_front_evolution_figure.py` (`8ba5f87`) with `campaign_data.py`, PR 76 @ `7fce855`; `make figure-front-evolution` | Drop-results and print-key CSVs as Fig. 2; checked against `manuscript/data/t3-prism-bo-front-evolution-me2.csv` and `t3-prism-bo-front-evolution.csv` (originally written by `bo/t3_prism_front_evolution.py` @ `65ff978` and @ `f66c363` on `claude/me2-objective-bo-20261029`) | PNG rendering only |
| Table 2 | `tab:seed-results` | "Seed-batch drop-tower results: 99 stabilized drops per specimen" | inline tabular | none (hand-typed) | Checkable against `manuscript/data/t3-prism-bo-batch-drop-results.csv` (t180 mean and sd), `t3-prism-bo-batch-print-key.csv` (mass) and `t3-prism-rebound-index-numbers.json` (I_reb per specimen, written by `scripts/analysis/rebound_index_numbers.py`, `7a23bee`); session records in `data/drop-tests/sobol-campaign/` @ `f6471ad` | No |
| Table 3 | `tab:batch-results` | "Model-recommended batch results, one row per Ax trial" | `\input{tables/batch-results}` = `manuscript/tables/batch-results.tex` (caption and label stay in the body) | `scripts/figures/build_batch_results_table.py` (`3fde974`, standard library only), PR 76 @ `7fce855` | `manuscript/data/t3-prism-bo-round{1,3,4}-{print-key,drop-results,designs,predictions}.csv`, `t3-prism-slicer-process-settings.csv` (designs and slicer settings copied from `bo/` @ `65ff978`) | No |
| Fig. 5 | `fig:batch4-pred-vs-meas` | "Batch-4 predictions against outcomes." | `figures/bo/t3-prism-bo-round4-predicted-vs-actual.pdf` | `scripts/figures/build_batch4_pred_vs_meas_figure.py` (`5017746`) with `campaign_data.py`, PR 76 @ `7fce855`; `make figure-batch4` | `manuscript/data/t3-prism-bo-round4-predictions.csv` plus the drop-results and print-key CSVs as Fig. 2 | PNG rendering only |
| Fig. 6 | `fig:three-print` | "Three prints of each batch-3 design." | `figures/analysis/round3-three-print.png` | `scripts/figures/round3_three_print_analysis.py` (`8ba5f87`), PR 76 @ `7fce855`; `make figure-three-print` (also rewrites `t3-prism-bo-round3-three-print.csv` and `-stats.json`) | `manuscript/data/t3-prism-bo-round3-{drop-results,reprint-drop-results,third-print-drop-results,predictions}.csv`, `t3-prism-bo-{batch,round1,round4}-drop-results.csv`, cross-check `t3-prism-bo-round3-three-print-checkin.json` (third-print files copied from `data/drop-tests/dran3-checkin/` @ `64e468e`, PR 86 branch) | PNG rendering only |
| Table 4 | `tab:sim-campaign` | "Simulation-only campaign: final hypervolume after 45 designs" | `\input{tables/sim-campaign}` = `manuscript/tables/sim-campaign.tex` | `scripts/figures/sim_campaign_tables.py` (`c009917`), PR 76 @ `7fce855`; `make sim` | `manuscript/data/sim/` (151 files: `envelope/`, `strain-era/`, `contrast_refs.csv`, `contrast_front_{envelope,strain}.csv`, `contrast_cloud_ratios.csv.gz`, cross-check summaries and `audits/`), verbatim copies of `simulations/outputs/` @ `94e53a8` (`copilot/explore-simulations-for-tensegrity`, PR 33). The simulator and campaign driver are only on that branch | No |

The Nomenclature `longtable` in `main.tex` is a symbol list, not a data table.

### Supplementary Information

| No. | Label | Caption starts | Included file | Generator, branch @ commit (last change) | Inputs | In Zenodo v0.1.0 |
|---|---|---|---|---|---|---|
| Table S1 | `tab:si-novelty` | "Positioning of this work against selected prior efforts" | inline tabular | none (hand-typed literature comparison) | Cited works in `manuscript/references.bib`; no data | No |
| Fig. S1 | `fig:si-joints` | "Five candidate strut-to-cable joint geometries" | `figures/joints/all_iso_montage.png`, `figures/joints/all_section_montage.png` | `cad/joint-design/render.sh` (OpenSCAD renders, then ImageMagick `montage`) on `copilot/explore-joint-design-for-petg-tpu` (PR 39) @ `2a644f5` (script and montages last changed `ef6bb2e`, 2026-05-12). The `figures/joints/` copies are the same blobs as `cad/joint-design/renders/all_{iso,section}_montage.png` @ `2a644f5`, copied onto the PR 76 line in `1669178` | `cad/joint-design/{A_anchor_bulb,B_dovetail,C_tpu_sleeve_overmold,D_eyelet_loop,E_tpu_rebar}.scad` and their `_section_Y.scad` variants @ `2a644f5` | No (neither images nor generator) |
| Fig. S2 | `fig:si-print-timelapse` | "Three frames from the build-chamber camera timelapse of plate 1" | `figures/photos/print-timelapse-plate1.jpg` | `scripts/figures/build_print_timelapse_figure.py` (`532461f`), PR 76 @ `7fce855` (needs ffmpeg; yt-dlp for `--download`) | YouTube `EmCLms7-Bd8` (frames at 0.75, 7.0 and 15.5 s); the video is not in git, only the frames in `figures/photos/timelapse/` | JPG rendering only |
| Table S2 | `tab:si-print-params` | "Multi-material print parameters on the Bambu Lab H2D" | inline tabular | none (transcribed by hand) | `bo/slices/t3-prism-bo-batch.H2D-MM-PLAstruts-TPUcables.as-printed.3mf` @ `65ff978`; `manuscript/data/t3-prism-slicer-process-settings.csv` (read out of the seed and batch-2 projects by `bo/t3_prism_slicer_settings.py` @ `65ff978`); the planned batch-3 and batch-4 settings from `t3-prism-bo-round{3,4}-designs.csv` (their projects as printed were not archived); the replicate jobs' slice settings and the seed and batch-2 G-code check from vertical-cloud-lab/byu-vcl issue 623 (`bambu/evidence/2027-01-01-issue-623/findings.json` @ `57de4a1`) | No |
| Fig. S3 | `fig:si-seed-designs` | "The nine Sobol seed designs at their commanded geometry" | `figures/bo/fig-seed-designs.pdf` | `scripts/figures/build_seed_designs_figure.py` (`5017746`) with `t3_prism_render.py` and `campaign_data.py`, PR 76 @ `7fce855`; `make figure-seed-designs` | `manuscript/data/t3-prism-bo-batch-print-key.csv`, `t3-prism-bo-batch-drop-results.csv` | PNG rendering only |
| Table S3 | `tab:si-printkey` | "Print key for the seed campaign" | inline tabular | none (hand-typed) | `manuscript/data/t3-prism-bo-batch-print-key.csv` (from `bo/` @ `3ad4dd6`), `t3-prism-article-print-covariates.csv` (written by `scripts/figures/print_covariate_audit.py`, `0be44cc`; its `tpu_nozzle_mm` of 0.4 marks the articles printed before the TPU High Flow kit, not a diameter, as `manuscript/data/README.md` says at HEAD) | No |
| Table S4 | `tab:si-printkey-r2` | "Print key for the model-recommended batches, first prints only." | inline tabular | none (hand-typed) | `manuscript/data/t3-prism-bo-round{1,3,4}-print-key.csv` | No |
| Table S5 | `tab:si-processing` | "Operational analysis parameters of the drop-tower pipeline" | inline tabular | none (hand-typed) | Constants in `scripts/analysis/drop_test_campaign_analysis.py` (`analyze_capture`, `t_drift_watch`) @ `f6471ad` (`copilot/add-drop-test-protocol-again`, PR 86) | No |
| Fig. S4 | `fig:si-replicate-specimens` | "Specimens of the three replicate-study designs" | `figures/photos/replicate-specimens-panel.jpg` | `scripts/figures/build_replicate_photo_panel.py` (`ebc7116`), PR 76 @ `7fce855` (run with `python -P`; fetches comments with `gh api`) | Photos and masses parsed at run time from issue 98 comments 5637649574, 6240858848, 6241852209 and 6241963239 (full-size photos not committed); IDs per `bo/replicate-study/t3-prism-replicate-print-key.csv` @ `65ff978` | JPG rendering only |
| Table S6 | `tab:si-round3-repeatability` | "Batch-3 repeatability as stabilized t180 over three prints" | inline tabular | none (hand-typed) | `manuscript/data/t3-prism-bo-round3-three-print.csv` and `-stats.json` (written by `round3_three_print_analysis.py`, Fig. 6), `t3-prism-bo-round3-predictions.csv` | No |
| Fig. S5 | `fig:si-importance` | "What the twelve-input SAAS surrogate uses" | `analysis/bo-review/figures/feature-importance-noise.pdf` | `analysis/bo-review/plot_fixes.py` (`ef7f2d9`), PR 76 @ `7fce855`; `make figure-si-surrogate` | `analysis/bo-review/data/importances/all-twelve-{fixed,learned}-512w256-s{0..3}.json` (fits by `analysis/bo-review/importances_stability.py`, `56ac725`, BoTorch 0.18.1 environment), `analysis/logocv-baselines/data/article-features.csv` | PNG rendering only (`surrogate_importance.png`) |
| Fig. S6 | `fig:si-logocv` | "Leave-one-design-out cross-validation of the SAASBO surrogate" | `analysis/bo-review/figures/logocv-parity-noise.pdf` | `analysis/bo-review/plot_fixes.py` (`ef7f2d9`), PR 76 @ `7fce855`; `make figure-si-surrogate` | Top row: `manuscript/data/t3-prism-bo-round5-logocv.csv`, a copy of `analysis/cv-signal-audit/data/full-nuts-rerun/` @ `1e17c3e` (`claude/cv-signal-audit-20260922`, PR 111; driver `rerun_logocv_full_nuts.py` exists only there). Bottom row: `analysis/logocv-baselines/data/ax-saasbo-inferred-noise-twelve/` (written by `analysis/logocv-baselines/rerun_logocv_six_param_sim.py`, `e018d4b`, from the campaign `bo/` @ `bbf7a62`) | PNG rendering only (`surrogate_parity.png`) |
| Table S7 | `tab:si-sim-campaign` | "Simulation-only campaign, t180 with envelope volume." | `\input{tables/si-sim-campaign}` = `manuscript/tables/si-sim-campaign.tex` | `scripts/figures/sim_campaign_tables.py` (`c009917`), PR 76 @ `7fce855`; `make sim` | `manuscript/data/sim/` (as Table 4) | No |
| Fig. S7 | `fig:si-sim-campaign` | "Simulation-only campaign. (a) Running hypervolume" | `figures/sim/sim-campaign.png` | `scripts/figures/sim_campaign_tables.py` (`c009917`), PR 76 @ `7fce855`; `make sim` | `manuscript/data/sim/` (as Table 4) | PNG rendering only |

### No generator found

- **Fig. 1 BO panel.** `figures/photos/overview/design-bo-panel.png` is a crop
  of `figures/overview-updated.png`, a proposal graphic added on main in
  `e50d1b8` (2026-03-14, "overview figure") and touched once more the same day
  in `fe1ba28`. No script or source file on any branch draws it. PR 84 comment
  5081845948 mentions a proposal `.pptx` source that was never committed, and
  PR 76 comment 7244380773 (2026-11-28) asked for its origin to be confirmed.
  Status: **replaced** (PR 76 comment 8196273088, 2026-12-29). The JMI draft
  draws a new panel, `jmi/figures/bo-panel.pdf`, with `jmi/figures/bo-panel.tex`
  (pgfplots) from the data that `jmi/figures/bo-panel.awk` (gawk) writes: a
  synthetic one-dimensional Gaussian-process and expected-improvement
  illustration, not campaign data, on `claude/jmi-submission-20261229` @
  `2097cbb`. The JMI Fig. 1 layout, `jmi/figures/overview-loop.tex`, still
  takes the other panels from `figures/photos/overview/`.
- **Photographs and video.** The overview photos, the corny7 photo, the
  replicate photos and the timelapse video have no generator by nature; only
  their crop and layout scripts exist (listed above).
- **Hand-typed tables.** Tables 1 and 2 and Tables S1 to S6 have no generator.
  Each data-derived one names the file it can be checked against in the table
  above. Table S1 is a literature comparison with no data.
- **Fig. 1 layout.** The TikZ source is itself the generator; it was written
  by hand.

### JMI draft additions (not in the arXiv version)

The JMI draft (`claude/jmi-submission-20261229` @ `2097cbb`) adds four tables,
one SI analysis and the redrawn Fig. 1 BO panel (see "No generator found")
that the arXiv version does not have:

- `tab:hv` (main) and `tab:si-hv-reference` (SI): numbers from
  `jmi/results-check/run.sh` with `hv.awk` and `hv_scenarios.awk` (gawk only),
  reading `manuscript/data/pareto_rebound_index_variants_articles.csv`; output
  in `jmi/results-check/results.txt` (`b608e40`). The LaTeX is hand-typed.
- `tab:copies` (main) and `tab:si-plate1` (SI): hand-typed from the replicate
  records in `data/drop-tests/1sne-checkin/` (`README.md`,
  `ch5-fault-and-replicates.md`) @ `f6471ad`, written by
  `scripts/analysis/drop_test_1sne_checkin_analysis.py` and
  `drop_test_1sne_ch5_replicates_analysis.py` on the same commit.
- The SI paragraph "Second video analysis: what the rebound index ranks"
  (added in `2097cbb`, no figure or table): the carriage shares (92% and
  27%), the Spearman ρ of -0.65 and -0.72 against t180, the center-of-mass
  ratios of 0.145 to 0.220 and the tip ratio of at most 0.39 are in
  `analysis/issue-134-video-velocity/README_round7_center_of_mass.md`, and
  ρ = 0.37 (p = 0.055) and 0.42 (p = 0.03) in `README.md` L194 to L196 of
  the same folder, @ `dff8299` on `claude/issue-134-20261228-2039` (no PR), a
  descendant of `4e4c0c2`, which the paper cited until 2026-12-30. **Since
  2026-12-30** Supplementary Note 8 is rewritten from the corrected tracking
  alone, the paper cites `dff8299` in place of `4e4c0c2` (since 2026-12-31
  in Supplementary Note 18), and `jmi/results-check/video.sh` recomputes
  every number.

### What was searched

- **This branch:** grep over the checkout (`scripts/`, `analysis/`,
  `figures/`, `manuscript/`, `jmi/`, `Makefile`, the figure and data READMEs).
- **Other branches:** `git grep` over all 117 remote branch tips in the mirror
  for every output file name (for example `front-evolution`,
  `round3-three-print`, `all_iso_montage`, `overview-updated`) in `*.py`,
  `*.sh`, `*.ipynb` and `Makefile`; blob ids compared with `git ls-tree` to
  confirm copies. Other hits are superseded variants
  (`scripts/figures/replot_vli_labels.py`, `presentation/build_seed_designs_figure.py`
  on `claude/issue-83-20260715-2018`), not the generators of the current
  figures.
- **Deleted content:** `git log --all --diff-filter=D` on `*.py`, `*.sh`,
  `*.tex`, `*.mmd` and `*.ipynb`. The only figure-related deletions are
  `figures/fab-workflow.tex` and `scripts/figures/make_round2_dummy_data.py`,
  neither of which feeds a current figure.
- **PR and issue discussion:** all 1,685 issue and pull-request conversation comments, fetched through
  the REST API, searched for the BO panel's origin.
