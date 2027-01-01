# Licenses

This repository holds the code and data behind the paper "Experiment-Driven
Bayesian Optimization of the Impact Response of Multi-Material 3D-Printed
Tensegrity-Inspired Structures" (Madsen, Christiansen, Han, Bal, Hill and Baird).
The paper's "Availability of data and materials" states the same terms:

| What | License | File |
|---|---|---|
| Code: scripts, programs, notebooks and build files | MIT | [`LICENSE`](LICENSE) |
| Data and figures: measurement records, processed results, tables, and figures with the photographs in them | Creative Commons Attribution 4.0 International (CC BY 4.0) | [`LICENSE-data`](LICENSE-data) |

These terms apply to every commit of the repository, including the commits
the paper cites, whether or not that commit contains the license files. To
credit the data or figures, cite the paper and this repository.

## Third-party material

These files are by others. Neither license above covers them; each keeps
its own terms.

| Path | What it is | Terms |
|---|---|---|
| `analysis/bo-review/figures/plotly-4.1.1.min.js` | plotly.js 4.1.1 by Plotly, Inc., which the interactive figure page in the same folder loads | MIT, with Plotly's notice at the top of the file |
| `jmi/tools/jmi.csl` | Citation style adapted from the American Chemical Society style of the Zotero Style Repository (Julian Onions and others) | CC BY-SA 3.0, as the file states; the adapted file keeps that license |
| `sterling-cv/resume.cls` | LaTeX résumé class by Trey Hunner, modified by LaTeXTemplates.com | the permission notice in the file |
| `literature/*.pdf` (nine files) | Published articles by other authors, kept for reference | their publishers' and authors' terms |
| `jmi/template/oae/` (and the copies of its files in `jmi/template/manuscript-jmi-latex.zip`) | JMI's LaTeX template from OAE Publishing (downloaded 2027-01-01 from https://www.oaepublish.com/jmi/manuscript_templates): the class `oae.cls` (copyright 2020 Zeping Lee), the style `oae.bst`, the template's images and its sample file, unchanged | the publisher's terms for authors preparing manuscripts; not licensed here |
| `MRG_Dillon_Hill_2023.pdf` | A 2023 BYU Mentored Research Grant proposal for another project, by Christopher R. Dillon and Jeffrey R. Hill, kept as an example | its authors' terms; not licensed here |

This list comes from a search on 2026-12-30 of the file names and file
headers on this branch, on main and at every commit the paper cites. Add
any third-party file committed later to the table.

## Posts and quotations by people who are not authors

The paper's Supplementary Materials 2 (`jmi/ai-history/`) reproduces the
project's GitHub posts, and is licensed like the data, under CC BY 4.0,
with two exceptions:

- **Posts by people who are not authors of the paper**, the lab members
  ronnie-guymon and timothy-commins, remain their own and are not covered
  by the CC BY 4.0 license.
- **Anything quoted from people outside the team**, such as an e-mail or a
  review passed on in a post, remains its authors' and is not covered by
  either license above. This holds wherever the quotation appears in the
  repository, for example in Supplementary Materials 2 or in the write-up
  of the outside review in `analysis/bo-review/`. Supplementary Materials 2
  paraphrases most such feedback instead of quoting it (its Section 4.4).
