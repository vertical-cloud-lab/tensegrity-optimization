# Where to send the tensegrity paper instead of JMD, 2026-11-28

Requested by @sgbaird on PR #76
([comment 7244372162](https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-7244372162)):
the submission to the ASME Journal of Mechanical Design (JMD) is on hold, so
find the next best journal, one better known in the self-driving lab (SDL)
community where it meets mechanical engineering. Compare four to six
candidates, recommend one and a runner-up, and list what the manuscript
would need to change. Nothing has been submitted.

## Recommendation

**Submit to Digital Discovery (Royal Society of Chemistry). Runner-up:
IEEE Transactions on Automation Science and Engineering (T-ASE).**

Digital Discovery is the candidate where the paper is most in front of the
SDL readership. It is the field's own journal and has published more SDL
papers than the other five candidates combined (38 SDL-titled papers
since its 2022 launch), including mechanics and 3D-printing loops and
three papers from the Brown group, whose work is the closest prior art.
Its rules suit the paper as it stands:

- no page limit, so the main text of about 9,000 words and the 25-page SI
  go in without cuts, in the arXiv layout;
- a CC BY preprint on arXiv is fine (disclose it at submission, and do not
  replace it with a revised version during review: RSC allows that only on
  ChemRxiv);
- RSC permits AI-assisted text, code and figures with disclosure, which
  removes the obstacle that stopped JMD;
- the lowest mandatory charge of the gold journals, £2,200.

Two costs. First, scope: Digital Discovery wants work "anchored in
chemistry". Its mechanics and 3D-printing papers show the door is open,
and Bayesian optimization and design of experiments are listed topics,
but the cover letter has to argue the polymer-materials and
BO-methods angle, and a desk rejection on scope is the main risk.
Second, packaging: a data reviewer runs the code, so the six branches
the code lives on have to become one runnable release before submission
(the first list below). The modest optimization gains matter less here than
at the other candidates, because this readership values what the paper does
deliver: how large print-to-print noise is, how the noise model changes the
surrogate, a data-quality gate, and a simulated benchmark of the strategy.

**Runner-up: IEEE T-ASE**, the strongest bridge between automation and
mechanical engineering among the candidates: impact factor 7.9, mechanical
engineering named in its scope, and no charge unless open access is chosen
(US$2,800). It has begun publishing SDL papers (three since 2025), and
IEEE allows AI-generated text, figures and code with disclosure. Against it:

- double-anonymous review, so the repository link and SI must be
  anonymized for review;
- a required Note to Practitioners;
- a cut of about a quarter, or $175 to $700 in overlength charges;
- no automation hardware in the paper;
- no IEEE ruling on CC BY preprints, worth a question to
  copyrights@ieee.org (publishing open access under CC BY sidesteps it).

npj Computational Materials has the highest impact factor (13.1) and a real
SDL readership, but its scope is computational materials, its format
(Methods in the main text, a 150-word abstract) would undo the 2026-10-25
move of methods to the SI, and it costs US$3,590. Advanced Intelligent
Systems has the cleanest scope fit for an engineering paper (no chemistry
anchor, single-anonymous review, no length limit found) and would be the
pick if the team wants to avoid both the scope argument and IEEE's
anonymization and page cuts; against it are the highest fee (up to
US$4,010), a narrower AI-writing clause, and a publisher that prefers
preprints under no-reuse licences.
TMECH and Device are not recommended: neither has published SDL work, TMECH
caps submissions at 11 pages, and TMECH's ASME co-sponsorship reopens the AI
question.

The closest prior work appeared in Science Advances and Nature
Communications (table below). Those journals select for large advances,
and this campaign's honestly reported, modest gains make them a long shot.

## Summary

| | Digital Discovery | IEEE T-ASE | npj Computational Materials | Advanced Intelligent Systems | IEEE/ASME TMECH | Device |
|---|---|---|---|---|---|---|
| Scope fit | **Good**, though its scope says "anchored in chemistry" | Partial | Partial | Partial to good | Poor | Poor |
| SDL-titled papers, 2020 to 2026 | **38** | 3 | 4 | 5 | 0 | 0 |
| Impact factor (2025) | 7.1 | 7.9 | **13.1** | not confirmed | 6.3 | Not confirmed |
| Open access and fee | Gold, £2,200 | Hybrid: free, or US$2,800 for open access | Gold, US$3,590 | Gold, up to US$4,010 | Hybrid: free, or US$2,800 for open access | Hybrid; fee not confirmed |
| Length | No page limit | 12 pages, then $175 a page; Note to Practitioners | No strict limit; 150-word abstract; Methods in the main text | No limit found | 11-page cap at submission | Not confirmed |
| Review | Single-anonymised, plus a data reviewer who runs the code; first decision in about 40 days | Double-anonymous | Not stated on the pages read | Single-anonymous ([DOAJ](https://doaj.org/toc/2640-4567)) | Single-anonymous | Not confirmed |
| CC BY arXiv preprint | Yes | Allowed; IEEE silent on the licence | Yes, any licence | Yes, though Wiley prefers no-reuse licences | As T-ASE | Yes (Cell Press accepts arXiv preprints) |
| Generative-AI policy | Compatible: disclose in cover letter, Methods (with prompts) and Acknowledgements | Compatible: disclose in acknowledgments | Compatible with care | Compatible with care | Unclear: IEEE allows, ASME co-sponsor prohibits | Probably compatible (Elsevier policy); Device's wording not confirmed |

How the evidence was gathered: author guidelines and policy pages read on
2026-11-28 (linked in each section; a few IEEE and TMECH pages were read
from Internet Archive copies because the live pages block automated
access), every cited paper checked against Crossref, and one Crossref
title count per journal as a like-for-like measure of how often each
publishes SDL work (`count_sdl_titles.sh`, output in
`sdl-title-counts.csv`). Before writing this, I searched for an earlier
comparison on this branch, on all 109 branches (including deleted
content) and in the issue and PR discussion; there was none.

## The six candidates

### Digital Discovery (Royal Society of Chemistry)

- **Scope.** "A journal for new thinking on machine learning, robotics and
  AI" that "welcomes both experimental and computational work on all topics
  related to the acceleration of discovery"
  ([journal page](https://www.rsc.org/journals-books-databases/about-journals/digital-discovery/)).
  The fuller statement narrows it: topics "such as screening, robotics,
  databases and advanced data analytics, broadly defined, but anchored in
  chemistry", with "Methods for Bayesian optimization and design of
  experiments" and "Papers at the interface of chemistry and other
  sciences" among the listed topics
  ([journal scope](https://www.rsc.org/publishing/journals/digital-discovery)).
  **Fit: good, with one scope risk.** An experiment-driven optimization
  loop with a repeatability study and a surrogate audit is its core
  subject matter, and it already publishes mechanics and 3D-printing
  loops (below). But a mechanics paper is not "anchored in chemistry", so
  the cover letter has to make the case: Bayesian optimization and design
  of experiments are listed topics, and the paper sits at the polymer
  materials interface (PLA and TPU co-printing, moisture and nozzle
  effects on printed properties).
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
  Aspuru-Guzik; associate editors include Milad Abolhasani and Joshua
  Schrier, and the advisory board Conor Coley, Shyue Ping Ong, Heather
  Kulik and Ian Foster
  ([boards](https://www.rsc.org/publishing/journals/boards-and-teams/digital-discovery)).
  Its 2026 AI4X Accelerate Conference themed collection, run with the
  Acceleration Consortium, closed on 2026-10-31. Impact factor 7.1 (2025,
  journal page); first decision in 40 days on average (46 for papers sent
  to review). 38 SDL-titled papers since its 2022 launch, more than the
  other five candidates combined (`sdl-title-counts.csv`).
- **Open access.** Gold open access only: £2,200 plus local taxes for
  submissions from 2026-01-01, 15% off for RSC members or member
  institutions, waivers for Research4Life countries; CC BY or CC BY-NC
  ([author guidelines](https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/digital-discovery)). No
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
  Two conditions: "full disclosure should be made at the time of
  submission" ([author responsibilities](https://www.rsc.org/publishing/journals/processes-and-policies/author-responsibilities)),
  and only ChemRxiv may host a revised version ("We allow preprints
  deposited in ChemRxiv (only) to be the revised version"), so the arXiv
  copy should not be replaced with a revised version while the paper is
  under review.
- **Generative AI: allowed with disclosure.** Use for "drafting text ...
  creating or editing figures, visualising results, refining code" must be
  declared in the cover letter, described in Methods "including prompts",
  and the models named in the Acknowledgements. AI "must not be used to
  alter images", which our crops and down-scaling do not do
  ([author responsibilities](https://www.rsc.org/publishing/journals/processes-and-policies/author-responsibilities)).
  **Compatible.**

### Advanced Intelligent Systems (Wiley)

- **Scope.** "An open access home for high-quality scientific and
  engineering research on artificial systems that recognize, process, and
  respond to stimuli/instructions and learn from experience", covering
  robotics, automation, AI and machine learning, control, smart and
  responsive materials and smart sensing
  (Wiley-VCH listings in [German](https://www.wiley-vch.de/de/shop/journals/1197-advanced-intelligent-systems-2501-de)
  and [English](https://www.wiley-vch.de/en/shop/journals/1198-advanced-intelligent-systems-2501-en)).
  **Fit: partial to good.** Machine-learning-driven design of a physical structure
  is in scope with no chemistry anchor, but the journal leans toward robots, sensors and smart
  materials, and the paper adds no new learning method.
- **SDL and closed-loop papers it has published** (Crossref-checked):
  - Abdel-Latif et al. 2020, "Self-Driven Multistep Quantum Dot Synthesis
    Enabled by Autonomous Robotic Experimentation in Flow",
    [10.1002/aisy.202000245](https://doi.org/10.1002/aisy.202000245)
  - Bettahar et al. 2023, "Rapid Improvement of Fiber Tensile Properties via
    In Situ Biomimetic Robotic Pulling and Bayesian Optimization"
    (mechanical properties), [10.1002/aisy.202300610](https://doi.org/10.1002/aisy.202300610)
  - Dahms et al. 2026, "A Self-Driving Lab for Solution-Processed
    Electrochromic Thin Films",
    [10.1002/aisy.202600008](https://doi.org/10.1002/aisy.202600008)
  - Also: He et al. 2026, "Bayesian Optimisation for the Experimental
    Sciences: A Practical Guide to Data-Efficient Optimisation of
    Laboratory Workflows",
    [10.1002/aisy.202501149](https://doi.org/10.1002/aisy.202501149)
- **Visibility.** Impact factor not confirmed from Wiley (third-party sites give 6.7
  to 7.6 for 2025). Known in the SDL community mainly through Abolhasani's
  flow-chemistry SDLs; 5 SDL-titled papers since 2020 out of about
  2,500 articles (`sdl-title-counts.csv`).
- **Open access.** Gold open access only, published under CC BY 4.0
  (Crossref licence metadata of
  [10.1002/aisy.202600008](https://doi.org/10.1002/aisy.202600008)). The APC is listed as up to US$4,010 / £2,950 / €3,390 with a
  waiver policy ([DOAJ](https://doaj.org/toc/2640-4567)); Wiley's own
  price page blocked automated access, so confirm it.
- **Length and format.** No word or page limit found (Wiley's author-guideline pages
  returned HTTP 403 to automated access); research articles, reviews and
  perspectives are the accepted types. Single-anonymous review
  ([DOAJ record](https://doaj.org/toc/2640-4567)).
- **CC BY arXiv preprint: yes, against Wiley's stated preference.** "Wiley
  encourages authors to submit manuscripts that they have already made
  available as a preprint where permissible by journal policy", but
  "Preferably, authors should only grant 'no re-use' licenses to their
  preprints" ([Wiley ethics guidelines](https://authors.wiley.com/ethics-guidelines/index.html)).
  A CC BY preprint is allowed; it is just not what Wiley prefers. AIS's
  own preprint terms (Wiley's Author Compliance Tool) were not checked.
- **Generative AI: allowed with disclosure.** "Authors may only use AI
  Technology as an additional tool in their writing process, not a
  replacement for their own expertise and judgement"; AI "may be used for
  creating data visualizations and illustrations"; and authors "should
  document all AI Technology used, including its purpose, whether it
  influenced key arguments or conclusions, and how they personally
  reviewed and verified any AI-generated content", disclosing it at
  submission ([Wiley ethics guidelines](https://authors.wiley.com/ethics-guidelines/index.html)).
  **Compatible, with care:** "an additional tool in their writing process"
  is narrower wording than RSC's or IEEE's.

### npj Computational Materials (Springer Nature)

Of the npj titles, npj Computational Materials is the one the SDL community
reads: 4 SDL-titled and 23 Bayesian-optimization-titled papers since 2020,
against 0 and 1 for npj Advanced Manufacturing and 1 and 0 for npj
Robotics (`sdl-title-counts.csv`). npj Advanced Manufacturing fits the
topic but is two years old and has published almost no SDL work.

- **Scope.** It "considers research that explores all aspects of applied
  computational approaches for the design of new materials, and for
  enhancing our understanding of existing materials", including
  "Integrative studies combining computational findings with experimental
  validation" and "Design of materials using machine learning and
  artificial intelligence"
  ([aims and scope](https://www.nature.com/npjcompumats/aims)).
  **Fit: partial.** The design loop is computational, but the paper is an
  experimental campaign on a printed structure rather than a material,
  so an editor could call it out of scope.
- **SDL and closed-loop papers it has published** (Crossref-checked; none
  on mechanics):
  - Liang et al. 2021, "Benchmarking the performance of Bayesian
    optimization across multiple experimental materials science domains",
    [10.1038/s41524-021-00656-9](https://doi.org/10.1038/s41524-021-00656-9)
  - Harris et al. 2025, "Active oversight and quality control in standard
    Bayesian optimization for autonomous experiments" (close to our seat
    gauge and replicate screening),
    [10.1038/s41524-024-01485-2](https://doi.org/10.1038/s41524-024-01485-2)
  - Choi et al. 2026, "Self-driving manufacturing: accelerating materials
    discovery with adaptive closed-loop processing",
    [10.1038/s41524-026-02204-9](https://doi.org/10.1038/s41524-026-02204-9)
  - Also: Low et al. 2024, evolution-guided Bayesian optimization in SDLs
    ([10.1038/s41524-024-01274-x](https://doi.org/10.1038/s41524-024-01274-x)),
    already cited in the manuscript, and S. G. Baird's Honegumi paper
    (2026, [10.1038/s41524-026-02156-0](https://doi.org/10.1038/s41524-026-02156-0)).
- **Visibility.** Impact factor 13.1 (2025), the highest of the six
  ([journal impact](https://www.nature.com/npjcompumats/journal-impact)).
  Widely read in materials informatics; SDL papers appear but are a small
  share of its output.
- **Open access.** Gold. APC for original research £2,790 / US$3,590 /
  €3,090, set by the acceptance date; CC BY or CC BY-NC-ND
  ([open access](https://www.nature.com/npjcompumats/open-access)).
- **Length and format.** "We do not impose strict limits on word count or
  page numbers", but: a title of up to 15 words; an abstract of up to 150
  words (ours is 200); Introduction without subheadings; Discussion with
  no limitations or conclusions section; Methods after the Discussion,
  and "All descriptions of Methods should be provided in the main
  manuscript file and not in the Supplementary Information"; about 60
  references; legends up to 350 words
  ([content types](https://www.nature.com/npjcompumats/content-types)).
  The paper would need restructuring, and the methods moved to the SI on
  2026-10-25 would have to come back.
- **CC BY arXiv preprint: yes.** Springer Nature lets authors choose any
  licence for a preprint, Creative Commons included, without effect on
  editorial consideration, and asks that the preprint's DOI and licence be
  declared at submission
  ([Nature Portfolio licence and self-archiving](https://www.nature.com/authors/policies/license.html),
  [Springer preprint sharing](https://www.springer.com/de/open-access/preprint-sharing/16718886)).
- **Generative AI: allowed with oversight and disclosure.** Springer
  Nature's framework permits "Drafting explanatory summaries", "Extensive
  copy editing or writing support" and similar uses "with human oversight,
  verification, and transparency through disclosure", and forbids
  "Generating hypotheses, analyses or conclusions and presenting them as
  human-derived" and "Using an LLM to generate core research reasoning
  without disclosure"
  ([Nature Portfolio AI policy](https://www.nature.com/nature-portfolio/editorial-policies/ai)).
  **Compatible, with care:** the disclosure has to make clear that the
  scientific judgement stayed with the authors.

### IEEE Transactions on Automation Science and Engineering (T-ASE)

- **Scope.** T-ASE "publishes fundamental papers on Automation, emphasizing
  scientific results that advance efficiency, quality, productivity, and
  reliability" and "encourages interdisciplinary approaches from computer
  science, control systems, electrical engineering, mathematics, mechanical
  engineering, operations research, and other fields"; each paper carries
  a Note to Practitioners
  ([IEEE Xplore](https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=8856)).
  **Fit: partial.** A loop that automates which designs get printed and
  tested is an automation-science case study, but the paper contributes
  no automation hardware, uses Ax and BoTorch as they come, and reports
  modest gains, so the Note to Practitioners has to carry the case.
- **SDL and closed-loop papers it has published** (Crossref-checked; none
  on mechanics or 3D printing):
  - Ahmed et al. 2025, "Toward Futuristic Autonomous Experimentation: A
    Surprise-Reacting Sequential Experiment Policy" (compared against
    Bayesian-optimization acquisition functions),
    [10.1109/tase.2024.3474549](https://doi.org/10.1109/tase.2024.3474549)
  - Ma et al. 2026, "Toward a High-Throughput Automated Materials
    Experimentation Platform: Hybrid-Automata-Inspired Modeling and
    Equipment Configuration Optimization",
    [10.1109/tase.2026.3702087](https://doi.org/10.1109/tase.2026.3702087)
  - Xue et al. 2026, "Environment-Aware Multi-Agent Framework for
    Self-Driving Laboratories",
    [10.1109/tase.2026.3659028](https://doi.org/10.1109/tase.2026.3659028)
  - Also: Yang et al. 2026 on anomaly handling in multi-robot SDLs
    ([10.1109/tase.2026.3726436](https://doi.org/10.1109/tase.2026.3726436))
    and Lim et al. 2021, a robotic organic-synthesis system
    ([10.1109/tase.2020.3036055](https://doi.org/10.1109/tase.2020.3036055)).
- **Visibility.** Impact factor 7.9 (2025, released 2026); editor-in-chief
  Mariagrazia Dotoli; sponsored by the IEEE Robotics and Automation Society
  ([RAS T-ASE page](https://www.ieee-ras.org/publications/t-ase),
  [editorial board](https://www.ieee-ras.org/publications/t-ase/editorial-board/)).
  Central to the automation community (CASE, ICRA, IROS), but SDL papers
  are rare: 3 SDL-titled papers since 2020 out of about 5,000 articles,
  all from 2025 and 2026 (`sdl-title-counts.csv`), and no SDL special
  issue.
- **Open access.** Hybrid. Open access under CC BY or CC BY-NC-ND costs
  US$2,800 for articles accepted from 2026-01-01, chosen after acceptance
  ([T-ASE information for authors](https://www.ieee-ras.org/publications/t-ase/information-for-authors-t-ase),
  [2026 IEEE APC list](https://journals.ieeeauthorcenter.ieee.org/wp-content/uploads/sites/7/2026-07-30-IEEE-Article-Processing-Charges-List.pdf)).
  Subscription publication is free apart from overlength charges.
- **Length and format.** No hard limit at submission, but "Submitted papers
  should be close to the intended length". A mandatory $175 per page
  beyond 12 typeset pages (the author page once says ten; the
  [FAQ](https://www.ieee-ras.org/publications/t-ase/frequently-asked-questions/)
  and the APC list say 12). Abstract at most 200 words, plus a 100 to 300
  word Note to Practitioners. IEEE two-column template. **Double-anonymous
  review**: no identifying GitHub links (RAS suggests anonymous.4open.science)
  and no acknowledgments until acceptance, though posting on arXiv is
  allowed
  ([RAS double-anonymous rules](https://www.ieee-ras.org/publications/rules-for-the-double-anonymous-review-process/)).
  The paper would run to about 13 to 16 IEEE pages, so $175 to $700 in
  overlength charges or a cut of up to a quarter (estimate).
- **CC BY arXiv preprint: allowed, but IEEE has not addressed the licence.**
  IEEE lets authors keep preprints on arXiv and "does not consider this to
  be a form of prior publication"
  ([post-publication policies](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/post-publication-policies/)).
  At submission the preprint must carry the notice "This work has been
  submitted to the IEEE for possible publication. Copyright may be
  transferred without notice, after which this version may no longer be
  accessible"; at acceptance, IEEE's copyright notice; at publication, the
  citation or the accepted manuscript
  ([submission policies](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/)).
  No IEEE text deals with a preprint already under CC BY. CC BY transfers
  no copyright, so the authors can still transfer it to IEEE, but the
  CC BY versions on arXiv stay up regardless. Publishing open access under
  CC BY removes the tension, since the notice rules "do not apply to
  articles published under IEEE open access conditions"
  ([PSPB Operations Manual](https://pspb.ieee.org/images/files/PSPB/opsmanual.pdf)
  §8.1.9.A.1). Ask copyrights@ieee.org before submitting.
- **Generative AI: allowed with disclosure.** "The use of content generated
  by artificial intelligence (AI) in an article (including but not limited
  to text, figures, images, and code) shall be disclosed in the
  acknowledgments section", naming the system, the sections and the level
  of use ([submission policies](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/)).
  The Robotics and Automation Society adds that "the use of AI tools is
  allowed and even encouraged in the process of paper writing and
  revising, within limits"
  ([RAS AI guidelines](https://www.ieee-ras.org/publications/guidelines-for-generative-ai-usage/)).
  **Compatible.** Under anonymous review the disclosure goes in a separate
  AI-use statement, since acknowledgments wait until acceptance.

### IEEE/ASME Transactions on Mechatronics (TMECH)

- **Scope.** "The synergetic integration of mechanical engineering with
  electronic and intelligent computer control in the design and manufacture
  of industrial products and processes", with mandatory experimental
  verification on hardware
  ([journal site, archived 2026-08-08](https://web.archive.org/web/20260808161735/http://www.ieee-asme-mechatronics.info/);
  the live site's certificate had expired on 2026-11-28). **Fit: poor.**
  The drop tower satisfies the hardware rule, but passive printed
  structures optimized offline contain no sensing, actuation or control.
- **SDL and closed-loop papers it has published.** None with an SDL or
  autonomous-experimentation title since 2020 (`sdl-title-counts.csv`).
  The closest (Crossref-checked):
  - Moya-Lasheras and Sagues 2020, "Run-to-Run Control With Bayesian
    Optimization for Soft Landing of Short-Stroke Reluctance Actuators"
    (Bayesian optimization on physical hardware),
    [10.1109/tmech.2020.2987942](https://doi.org/10.1109/tmech.2020.2987942)
  - Inyang-Udoh et al. 2022, "A Learn-and-Control Strategy for Jet-Based
    Additive Manufacturing",
    [10.1109/tmech.2022.3175949](https://doi.org/10.1109/tmech.2022.3175949)
  - Zha et al. 2024, "Design and Control of a Collision-Resilient Aerial
    Vehicle With an Icosahedron Tensegrity Structure" (tensegrity under
    impact, not the method),
    [10.1109/tmech.2023.3346749](https://doi.org/10.1109/tmech.2023.3346749)
- **Visibility.** Impact factor 6.3 (2025); editor-in-chief Xiaobo Tan
  ([IEEE Xplore](https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=3516)).
  Strong in mechatronics and tensegrity robotics; absent from SDL work.
- **Open access.** Hybrid, US$2,800 on the 2026 IEEE APC list (the
  journal's own page still says US$2,345). Overlength charge US$200 per
  page for pages 9 to 12.
- **Length and format.** Regular papers that "exceed the 11 IEEE double
  column page limit (including all references and authors bios) will be
  returned without review"; 8 pages free, 12 at most in final form;
  abstract at most 200 words; single-anonymous review
  ([information for authors, archived](https://web.archive.org/web/20260808165259/https://www.ieee-asme-mechatronics.info/information-for-authors/)).
  The paper would have to lose a quarter to a third of its length.
- **CC BY arXiv preprint:** the same IEEE policy as T-ASE.
- **Generative AI: needs care.** IEEE's policy governs, since IEEE publishes
  the journal, but ASME co-sponsors it, and ASME's position statement, the
  reason JMD is on hold, "prohibits the use of generative AI in the
  creation of content for journal submissions"
  ([ASME](https://www.asme.org/publications-submissions/journals/information-for-authors/ai-position-statement)).
  Whether TMECH's editors apply it is not stated anywhere; ask first.

### Device (Cell Press)

- **Scope.** Device's own pages (cell.com and ScienceDirect) returned HTTP
  403 to automated access on 2026-11-28, so its scope statement is not
  quoted here. Its papers, judging from the Crossref search hits, are
  engineered devices: wearables, implantables, soft actuators, robotic
  sensing platforms and energy devices. **Fit: poor.** A design-optimization
  campaign on passive printed cells is not a device paper.
- **SDL and closed-loop papers it has published.** None found: no SDL or
  autonomous-experimentation title among its 672 articles since its 2023
  launch (`sdl-title-counts.csv`); its "closed-loop" papers are medical and
  catalytic devices.
- **Visibility.** A Cell Press journal launched in 2023, with no SDL
  presence found; impact factor not confirmed.
- **Open access.** Hybrid: Crossref lists Elsevier's user licence, not a
  Creative Commons one, on a 2026 article
  ([10.1016/j.device.2026.101049](https://doi.org/10.1016/j.device.2026.101049)).
  The open-access fee could not be confirmed.
- **Length and format.** Not confirmed (pages blocked).
- **CC BY arXiv preprint: probably yes.** Cell Press considers papers
  already posted on arXiv and similar servers
  ([Weizmann Institute OA FAQ](https://weizmann.libanswers.com/oajournals/faq/358280),
  [Cell Press CrossTalk](https://crosstalk.cell.com/blog/lets-talk-about-preprint-servers));
  no licence restriction turned up, but Device's own policy was not
  readable.
- **Generative AI: probably compatible.** Cell Press belongs to Elsevier,
  whose policy (updated June 2026) says authors "can use AI tools to
  support them" in writing, with a separate AI declaration, allows AI in
  "code development and data analysis" if the Methods describe it, and
  bars AI "to create or alter images that represent primary observed or
  experimental data"
  ([Elsevier](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals)).
  It adds that "the range of AI use varies depending on the journal", and
  Device's own wording was not readable, so confirm.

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
   impact of your work", the AI declaration, and the arXiv preprint
   ("full disclosure should be made at the time of submission"). It also
   has to answer the scope question, since the journal wants work
   "anchored in chemistry": point to its listed topic "Methods for
   Bayesian optimization and design of experiments", to the polymer
   side of the paper (PLA and TPU co-printing, moisture, nozzle and
   print-to-print effects), and to the mechanics and 3D-printing loops it
   has already published. `manuscript/cover-letter.md` was written for
   JMD and needs rewriting for this audience.
7. **Format:** "there is no page limit for Full papers" and the template is
   optional, so the arXiv layout can be submitted as it is, with the SI as
   the Supplementary Information file. The abstract must be 50 to 250 words
   (ours is 200). Review is single-anonymised, so the arXiv preprint causes
   no conflict, and transparent peer review is optional. While the paper
   is under review, leave the arXiv version as it is: RSC allows a revised
   pre-acceptance version only on ChemRxiv.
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
