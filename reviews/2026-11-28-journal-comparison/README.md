# Where to send the tensegrity paper instead of JMD, 2026-11-28

Requested by @sgbaird on PR #76
([comment 7244372162](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-7244372162)):
the submission to the ASME Journal of Mechanical Design (JMD) is on hold, so
find the next best journal, one better known in the self-driving lab (SDL)
community where it meets mechanical engineering. Compare four to six
candidates, recommend one and a runner-up, and list what the manuscript
would need to change. Nothing has been submitted.

(Work in progress in run 46179970225: the comparison table, the other five journals and the recommendation are being added.)

### Digital Discovery (Royal Society of Chemistry)

- **Scope.** "A journal for new thinking on machine learning, robotics and
  AI" that "welcomes both experimental and computational work on all topics
  related to the acceleration of discovery"
  ([journal page](https://www.rsc.org/journals-books-databases/about-journals/digital-discovery/)).
  **Fit: good.** An experiment-driven optimization loop with a
  repeatability study and a surrogate audit is its core subject matter,
  and it already publishes mechanics and 3D-printing loops.
- **SDL and closed-loop papers it has published** (Crossref-checked; all
  four are mechanics or additive manufacturing):
  - Snapp and Brown 2023, "Driving school for self-driving labs",
    [10.1039/d3dd00150d](https://doi.org/10.1039/d3dd00150d)
  - Hernández-del-Valle et al. 2023, "Robotically automated 3D printing and
    testing of thermoplastic material specimens" (printing plus Charpy
    impact tests), [10.1039/d3dd00141e](https://doi.org/10.1039/d3dd00141e)
  - Myung et al. 2025, "Multi-objective Bayesian optimization: a case study
    in material extrusion", [10.1039/d4dd00281d](https://doi.org/10.1039/d4dd00281d)
  - Adesiji et al. 2026, "Benchmarking self-driving labs",
    [10.1039/d5dd00337g](https://doi.org/10.1039/d5dd00337g)
  - Also: Rooney et al. 2022, an SDL for adhesives
    ([10.1039/d2dd00029f](https://doi.org/10.1039/d2dd00029f)), and Hysmith
    et al. 2024 on human-in-the-loop SDLs
    ([10.1039/d4dd00040d](https://doi.org/10.1039/d4dd00040d)).
- **Visibility.** The SDL field's dedicated journal. Editor-in-chief Alán
  Aspuru-Guzik; impact factor 7.1 (2025, journal page). 38 SDL-titled
  papers since its 2022 launch, more than the other five candidates
  combined (`sdl-title-counts.csv`).
- **Open access.** Gold open access only, APC £2,200 (journal page); no
  agreement covering BYU turned up, so ask the BYU library. Recent
  articles carry CC BY 3.0 (Crossref licence metadata, e.g.
  [10.1039/d5dd00337g](https://doi.org/10.1039/d5dd00337g)).
- **Length and format.** "There is no page limit for Full papers", though
  "the appropriateness of length to content will be taken into
  consideration"; abstract 50 to 250 words; template optional; a
  table-of-contents graphic at revision; single-anonymised review, plus a
  data reviewer who runs the code
  ([author guidelines](https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/digital-discovery)).
- **CC BY arXiv preprint: yes.** RSC journals accept "deposition of a
  preprint version of the article in commercial and non-commercial
  repositories (e.g. ArXiv, ChemRxiv)" and state no restriction on the
  preprint's licence
  ([processes and policies](https://www.rsc.org/publishing/journals/processes-and-policies)).
- **Generative AI: allowed with disclosure.** Use for "drafting text ...
  creating or editing figures, visualising results, refining code" must be
  declared in the cover letter, described in Methods "including prompts",
  and the models named in the Acknowledgements. AI "must not be used to
  alter images", which our crops and down-scaling do not do
  ([author responsibilities](https://www.rsc.org/publishing/journals/processes-and-policies/author-responsibilities)).
  **Compatible.**

## What the manuscript would need for Digital Discovery

Starting from the arXiv version (`arxiv/main.tex`), which already drops the
JMD-only items. Requirements are quoted from the
[Digital Discovery author guidelines](https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/digital-discovery)
and the RSC
[author responsibilities](https://www.rsc.org/publishing/journals/processes-and-policies/author-responsibilities)
page, both read on 2026-11-28.

### Required by the journal

1. **AI disclosure in three places.** RSC requires that any use of
   generative AI "when drafting text, translating content, formatting data,
   creating or editing figures, visualising results, refining code, or
   compiling references" be "declared at submission within the cover
   letter", with "a statement within the Experimental/Materials and Methods
   section outlining how the tool was used, including prompts", and the
   tool names and model versions in the Acknowledgements. The preprint's AI
   Use Statement and Methods 3.6 hold most of this. Move the model list into
   the Acknowledgements, and make the Methods statement point to the
   prompts: each Action run's prompt is the triggering comment, and
   `manuscript/AI-USE.md` already lists the runs on PR #76, PR #121 and issue #134.
   The campaign runs on PR #102 and the Copilot sessions need the same
   pointer. Copy editing with AI needs no declaration.
2. **Code and data a reviewer can run.** "Referees must have access to the
   code and data during the peer-review process", and a data reviewer
   "verifies that the code is functional and reproduces the reported
   findings". Today the code sits at six commits on six branches. Before
   submitting, put it in one tagged release with a LICENSE, an environment
   file that pins `ax-platform==0.5.0` and BoTorch, and a map from each
   table and figure to the script and command that make it. Ship the
   cached fold-level outputs so the reviewer need not rerun the two-hour
   NUTS cross-validation. At acceptance, the Data availability statement
   must give DOIs for "both the most recent and archived versions of the
   software or code" (Zenodo).
3. **Logs for the LLM output the paper reports.** The guidelines ask for
   input and output logs, "the model identifier and generation date" where
   an LLM's output is part of the work. That applies to the Edison review
   of the objective choices in the Discussion. Its records are in
   `edison-trajectories/`; cite them in the Data availability statement.
4. **Statements, in this order:** "Conflicts of interest" ("There are no
   conflicts to declare."), "Data availability", then "Acknowledgements"
   (funding and AI tools). Add an "Author contributions" section in CRediT
   terms, which the journal "strongly recommend[s]"; the manuscript has
   none.
5. **Table-of-contents entry, due at revision:** an original graphic at
   most 8 cm wide and 4 cm high, TIFF at 600 dpi or more, made by a
   co-author, with no logos or brand names (so no Bambu Lab branding), plus
   one or two sentences of at most 250 characters.
6. **Cover letter:** "a succinct statement about the importance and/or
   impact of your work", plus the AI declaration. `manuscript/cover-letter.md`
   was written for JMD and needs rewriting for this audience.
7. **Format:** "there is no page limit for Full papers" and the template is
   optional, so the arXiv layout can be submitted as it is, with the SI as
   the Supplementary Information file. The abstract must be 50 to 250 words
   (ours is 200). Review is single-anonymised, so the arXiv preprint causes
   no conflict, and transparent peer review is optional.
8. **Smaller items.** The Nomenclature and keywords are JMD conventions;
   drop them or move the nomenclature to the SI. The guidelines ask that
   "Figures should include error bars where appropriate": the batch-4
   figure leaves out predictive uncertainty for legibility, so expect a
   reviewer to ask, and keep a version with intervals in the SI.

### What an SDL reviewer will ask for

1. **Position the paper in the SDL literature.** Background 2.3 cites no
   SDL work. Add a paragraph on the mechanics SDLs listed below,
   especially Snapp et al. 2024, and rows for them in SI Table S1. Cite a
   review of the field, for example Abolhasani and Kumacheva 2023
   ([10.1038/s44160-022-00231-0](https://doi.org/10.1038/s44160-022-00231-0))
   or Tom et al. 2024
   ([10.1021/acs.chemrev.4c00055](https://doi.org/10.1021/acs.chemrev.4c00055)).
2. **Say where the loop sits on the autonomy scale.** The optimizer chose
   the designs, and people printed, handled and tested every specimen.
   That is a human-in-the-loop SDL; Hysmith et al. 2024
   ([10.1039/d4dd00040d](https://doi.org/10.1039/d4dd00040d)) and the
   "frugal twin" review (Lo et al. 2024) give the vocabulary. Don't call
   it autonomous.
3. **Lead with what other SDLs can use.** The journal judges full papers on
   "originality, quality of scientific content and contribution to existing
   knowledge", and the modest optimization gains will not carry the paper
   on their own. What transfers: print-to-print variation about an order
   of magnitude above the within-session noise the model was given; a
   learned-noise surrogate that ranks held-out designs better than the
   known-noise one the campaign used (Spearman 0.55 against 0.32 for
   transmissibility); the seat gauge as an automatic data-quality check;
   and the simulation-only benchmark as a cheap way to choose a strategy
   before spending prints (compare Snapp and Brown 2023 and Adesiji et al.
   2026, "Benchmarking self-driving labs",
   [10.1039/d5dd00337g](https://doi.org/10.1039/d5dd00337g)).
4. **The "Pre-Registered Review" heading** (readiness review item 12):
   this audience knows what pre-registration means, and there was no
   registry. "Independent review of the objective choices" is safer.

## Where the closest prior work was published

The closest published work is the mechanics self-driving lab of Keith
Brown's group at Boston University: Bayesian optimization of 3D-printed
structures for toughness and energy absorption, with printing and
mechanical testing in the loop. None of it is cited in the manuscript yet.
Each DOI below was checked against Crossref on 2026-11-28.

| Year | Paper | Journal | DOI |
|---|---|---|---|
| 2020 | Gongora et al., "A Bayesian experimental autonomous researcher for mechanical design" | Science Advances | [10.1126/sciadv.aaz1708](https://doi.org/10.1126/sciadv.aaz1708) |
| 2021 | Gongora et al., "Using simulation to accelerate autonomous experimentation: A case study using mechanics" | iScience | [10.1016/j.isci.2021.102262](https://doi.org/10.1016/j.isci.2021.102262) |
| 2022 | Gongora et al., "Designing lattices for impact protection using transfer learning" | Matter | [10.1016/j.matt.2022.06.051](https://doi.org/10.1016/j.matt.2022.06.051) |
| 2023 | Snapp and Brown, "Driving school for self-driving labs" | Digital Discovery | [10.1039/d3dd00150d](https://doi.org/10.1039/d3dd00150d) |
| 2024 | Snapp et al., "Superlative mechanical energy absorbing efficiency discovered through self-driving lab-human partnership" | Nature Communications | [10.1038/s41467-024-48534-4](https://doi.org/10.1038/s41467-024-48534-4) |
| 2026 | Adesiji et al., "A modular approach to studying polymer processing using a self-driving lab" | Digital Discovery | [10.1039/d6dd00146g](https://doi.org/10.1039/d6dd00146g) |

Snapp et al. 2024 is the nearest neighbour: 3D-printed energy absorbers, an
experiment-driven Bayesian optimization campaign, and people working
alongside the automated loop. A reviewer from the SDL community will expect
the paper to say how it differs. Gongora et al. 2022 (impact-protection
lattices) and Snapp and Brown 2023 (simulated campaigns used to choose SDL
strategies, as in our simulation-only campaign) are the next closest.

S. G. Baird's own SDL and Bayesian-optimization papers are in
Digital Discovery ([2022](https://doi.org/10.1039/d1dd00028d),
[2024, the "frugal twin" review](https://doi.org/10.1039/d3dd00223c)),
Matter ([2022](https://doi.org/10.1016/j.matt.2022.11.007),
[2026](https://doi.org/10.1016/j.matt.2026.102757)) and npj Computational
Materials ([2026, Honegumi](https://doi.org/10.1038/s41524-026-02156-0)).

## The CC BY 4.0 preprint

The preprint will be posted under CC BY 4.0 (see `arxiv/METADATA.md`).
arXiv says the licence "is irrevocable and cannot be changed"
([arXiv licence help](https://info.arxiv.org/help/license/index.html)), so
the question for each journal is whether it reviews a manuscript that is
already public under CC BY. The table above answers it for each candidate.
For JMD, ASME says a preprint is not prior publication and that authors
"should be careful not to assign copyright during the preprint process"
([ASME, Open Access](https://www.asme.org/publications-submissions/journals/information-for-authors/open-access));
CC BY assigns no copyright, so JMD also stays open.
