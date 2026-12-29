---
geometry: margin=0.7in
fontsize: 10pt
pagestyle: empty
header-includes:
  - \usepackage{enumitem}
  - \setlist{nosep, leftmargin=1.2em}
  - \setlength{\parskip}{3pt}
---

# Tensegrity paper for JMI: what changed and what you need to confirm

Prepared 2026-12-29 for submission to the *Journal of Materials Informatics*
special topic on metamaterials on **Thursday 2026-12-31**. Files: `jmi/` on the
branch `claude/jmi-submission-20261229` (PR #150): `manuscript.pdf`,
`supplementary.pdf`, `submission/cover-letter.pdf`.

**Changes since the version you last read** (your group review of 2026-11-05)

1. *November (JMD and arXiv versions).* Methods, Results and Discussion were
   condensed; the analysis filter is now described as it was run; the AI use
   is disclosed in full. The arXiv preprint (2026-11-28, CC BY 4.0) is still
   on hold in moderation.
2. *The best design is no longer the headline.* corny7's 0.803 is one print.
   The three copies from the 2026-10-17 plates read 0.91 to 0.97, about level
   with the best seed specimen (0.893). The paper now reports those copies
   (new Table 5 and a Supplementary table of every session).
3. *Hypervolume.* The 56% gain is 35 to 38% with corny7 at its copy readings,
   and 35% without it (new Table 4). The percentage also depends strongly on
   the reference point (Supplementary table).
4. *Rebound index.* From the video analysis on issue 134, the paper now says
   that a low m·e² mostly marks a stiff specimen, not one that absorbs more
   energy: where the index is defined, in the results, and in the limitations.
5. *Framing.* The loop is called human-in-the-loop, not autonomous. The
   introduction presents the prism as a candidate unit cell for metamaterials,
   without lattice claims, and compares the work with self-driving labs
   (Brown group included); 23 new references, each checked against Crossref.
6. *Format.* JMI's section order (Discussion is now part of Results and
   Discussion), a 245-word abstract, a Declarations block with draft author
   contributions, a graphical abstract, and a Word copy. Fig. 1's
   optimization panel was redrawn from plotting code.
7. *A correction found while checking.* Methods said Ax 0.4 ran the early rounds;
   the record shows Ax 0.5.0 for every fit, and the text now says so.

**What each of you needs to confirm** (violet text in the PDF marks drafts)

- **Everyone:** read the PDF and say you approve submission (the cover letter
  says all authors approved); check your roles in the author contributions;
  send your e-mail address and ORCID iD; answer what you can of the 14
  reviewer questions at the end of `submission/reviewer-read.md`.
- **Everyone, Supplementary Materials 2** (`ai-history/ai-history.pdf`, the
  history of the AI prompts and posted outputs): it says "not recorded"
  wherever the record does not show what a person checked or why an output
  was kept. Fill in your rows among those listed in `ai-history/README.md`.
- **Marcus:** every campaign specimen used the captive-core joint (Design F);
  the TPU nozzle hardware and 240 °C; what failed on 2026-10-19 (the 10,000 g
  accelerometer or the CH5 cable); whether the IDETC 2026 extended abstract
  is in the proceedings; how the specimen and top sensor are mounted, and
  why corny1 and corny3 were not re-seated.
- **Audrey:** is the specimen on the carriage in Fig. 1 a campaign specimen,
  or mdt6ja from the July print-defects study?
- **Jinkwan:** is the GitHub account `ctrhjk` yours? Who ran the 2026-10-17
  replicate plates and their drops?
- **Jeff:** your roles (conceptualization, resources, supervision, funding);
  the Mentored Research Grant award number and any other funding; agreement
  to JMI as co-corresponding author.
- **Sterling:** submit now with these claims, or wait for a corny7 re-test;
  the fee waiver; who submits; a Zenodo version that holds every commit the
  paper cites; the reviewer list; naming the student behind the video
  analysis in the Acknowledgments.
