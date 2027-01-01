---
geometry: margin=0.55in
fontsize: 10pt
pagestyle: empty
header-includes:
  - \usepackage{enumitem}
  - \setlist{nosep, leftmargin=1.2em}
  - \setlength{\parskip}{3pt}
---

# Tensegrity paper for JMI: what changed and what you need to confirm

Prepared 2026-12-29, updated 2027-01-01, for submission to the *Journal of
Materials Informatics* special topic on metamaterials on **Thursday
2026-12-31**. Files: `jmi/` on the branch `claude/jmi-ai-history-20261229`
(PR #151): `template/manuscript-jmi.pdf`, `supplementary.pdf`, the cover letter.

**Changes since the version you last read** (your group review of 2026-11-05)

1. *November drafts.* Methods, Results and Discussion were condensed; the
   filter is described as it was run; the AI use is disclosed in full. The
   arXiv submission was never announced and is being withdrawn; a ChemRxiv
   preprint is planned instead.
2. *The best design is no longer the headline.* corny7's 0.803 is one print.
   Its three copies, tested on 2026-10-17 in sessions with instrument faults,
   read 0.91 to 0.97, so the paper calls the design's value unconfirmed. It
   reports those copies as indications, not measurements (new Table 5 and a
   Supplementary table of every session).
3. *Hypervolume.* The 56% gain is 35 to 38% with corny7 at its copy readings,
   and 35% without it (new Table 4). The percentage also depends strongly on
   the reference point (Supplementary table) and on the rebound measure: integrating the top
   accelerometer (issue 134) gives about 13% (new Supplementary Note 17).
4. *Rebound index.* In the corrected video tracking of issue 134 (27
   specimens of 18 designs, 81 drops), the top vertex never makes the
   free-flight hop that the rebound index assumes, so the paper does not
   present the index as a measure of absorbed energy. The correlations are
   in Supplementary Note 8 only, with no reading about stiffness, and the
   abstract, cover letter and graphical abstract no longer mention the video.
5. *Framing.* The loop is called human-in-the-loop, not autonomous. The
   introduction presents the prism as a candidate unit cell for metamaterials,
   without lattice claims, and compares the work with self-driving labs; 23
   new references, each checked against Crossref.
6. *Format.* JMI's section order (Discussion is now part of Results and
   Discussion), a 165-word abstract, a Declarations block with draft author
   contributions, a graphical abstract, and a Word copy. Fig. 1's
   optimization panel was redrawn from plotting code.
7. *A correction found while checking.* Methods now says Ax 0.5.0 ran every
   fit, as the record shows (not Ax 0.4).
8. *Marcus's and Jinkwan's answers (PR #76, 2026-12-29 to 12-31).* Every
   specimen used the captive-core joint; on 2026-10-19 the base
   accelerometer's cable broke at its connector; Audrey printed the
   replicate plates and Jinkwan tested plate 1 (the Validation role; item 16);
   the re-seats asked for on 2026-09-15 were planned, but the tower was
   halted first. Methods now give the three elastic cords that tied each
   specimen down, and the TPU nozzle as 0.6 mm (not 0.4 mm), with Bambu's
   TPU High Flow kit from 2026-08-17 (the nozzle before the kit was also
   0.6 mm; item 15). Jinkwan's e-mail and ORCID iD are in.
9. *Sterling's decisions (PR #151, 2026-12-30).* Sterling submits the paper
   (his ORCID iD is in). Licenses: MIT for code, CC BY 4.0 for data and
   figures. Suggested reviewers: Filipe Amarante dos Santos and Juan E. Florez-Coronel,
   with their earlier feedback to the students declared to the editor.
10. *Justin Bal is an author* (Sterling, PR #151, 2026-12-30): fourth, outside
   the co-first group, so the Acknowledgments no longer thank him. His roles
   are violet drafts: methodology, validation and formal analysis of the
   high-speed video, and review and editing. Supplementary Materials 2 now
   also gives the team's posts on GitHub.
11. *Marcus's review of the draft (PR #76, 2026-12-31; PR #152).* The top
   sensor is held with wax inside its pocket and taped around the outside,
   the base sensor with wax and tape over it, and the cord tension was not
   measured (all plain text; the last two from his answers on PR #151). The main
   text has fewer dates and less detail on the plate-1 faults (the full
   record stays in Supplementary Note 11), and no longer mentions felt.
   Methods says why the rebound fraction is squared and that no printed
   batch was chosen with the squared form (the rest of the paper and the
   Supplementary Materials now say the same), why timing was used rather than
   integration, and Path Forward names integration as the next step.
   Methods says why the materials were chosen (item 15).
   Section 3.2 adds that weighing amdjwm would lower the hypervolume gain
   from 56% to about 49% (28 to 29% without corny7) with the final front
   unchanged; Supplementary Note 12 gives the details. The abstract now
   leads with the results, as Marcus asked, and it and the Conclusions give
   the gain of about 13% with the integrated rebound fraction (Sterling
   approved both on 2026-12-31).
12. *Final audits (PR #151, 2026-12-31).* Methods now says that the
   acquisition was the log form of qNEHVI and gives the reference point Ax
   inferred for each batch: (1.023, 14.7 mJ) for batch 2 and (1.011, 6.2 mJ)
   for batches 3 and 4, not the (1.35, 15 mJ) the hypervolumes are reported
   at. It also says that the batch-3 infill came from a Latin hypercube.
   Section 3.2 gives the ranking of all three batches (Spearman 0.12, 0.20
   and 0.82). The corny7 copies read 0.11 to 0.17 above the first print (the
   Limitations said 0.09 to 0.14). For JMI's policy on AI (author
   instructions, section 7.1), Section 2.6 names each tool, model and maker,
   and the AI statement is also titled "Declaration of Generative AI Use"
   and uses the journal's sentences. The Word copy now starts with the
   title.
13. *Shorter version (Sterling approved it; PR #153, merged 2026-12-31).*
   The main text is about 1,500 words shorter (31 pages, 73 references)
   and removes no result. Each caveat is stated once where it matters; the
   contributions list is a paragraph; the hypervolume and Limitations
   paragraphs are shorter; the section on the prespecified review is now
   in Supplementary Note 7; and the list of commits is now Supplementary
   Note 18. The abstract and Conclusions are unchanged.

14. *Final round (Sterling, 2026-12-31).* The AI declaration and the cover
   letter's paragraph on AI use are final, with a plain reason in the
   journal's "due to" clause. The Acknowledgments section is removed: no
   one outside the author list is named. The funding statement now cites
   the Brigham Young University Mentored Research Grant awarded to Jeff
   and Sterling (the award notice gives no number), and both are listed
   under Funding acquisition.
15. *Marcus's answers (PR #151, 2026-12-31 evening).* The top sensor's
   cable was draped over a lever box on the wall for consistent slack, not
   tied off. TPU 85A was chosen over the harder 90A and 95A for its
   material properties, and PLA because it is light and inexpensive
   (adhesion: see item 19). The TPU nozzle was 0.6 mm
   before and after the High Flow kit. All three are plain text now. The
   cover letter gives the IDETC talk (IDETC2026-196415, Houston, on
   25 August 2026) and says it is not in the proceedings, which a check
   confirmed.
16. *Jinkwan's answers (PR #151, 2026-12-31 evening).* Jinkwan confirmed
   his roles, Validation included, and the account of plate 1 in
   Supplementary Note 11. He agrees with Marcus that the plate-1 data
   recorded while the base accelerometer's cable was failing can't be
   trusted, which the paper already says, so that text is unchanged. His
   Validation role is plain text now, and he approved the submission.
17. *Audrey's answers (PR #151, 2026-12-31 evening).* While printing, Audrey
   narrowed the TPU temperature range and printed at 235 to 240 °C, which
   is what the seed and batch-2 slicer projects record (240 °C; their
   235 °C first-layer value never applies, because the TPU starts at
   layer 5 or 6), so Supplementary Table 2's 240 °C is plain text now.
   She confirmed that the TPU nozzle before the High Flow kit was a regular
   0.6 mm nozzle. Her e-mail and ORCID iD are in. She is still working on
   edits and has not yet approved the submission.
18. *Sterling's decisions (PR #151, 2026-12-31, after the 4 pm cutoff).* The
   video sentence is out of the abstract, the cover letter and the graphical
   abstract. The funder sentence is final, and the Mentored Research Grant
   is the only funding. The Acknowledgments thank Xavier Zaitzeff, whose
   name Sterling confirmed that evening. The other fallbacks are applied:
   Justin's and Audrey's roles are plain text, the form gives Justin's BYU
   e-mail, and Jeff's iD as his public record gives it.
19. *Audrey's edits (PR #151, 2027-01-01).* All 41 comments on pp. 1 to 8
   are in, with three corrections: PLA and TPU do not adhere well (the
   joint holds the cables), both nozzles were 0.6 mm (as our slicer
   required), and bubbles appear in all tendons. "Make" is now "Fabricate".
      Batch 3 and 4 filament settings are now planned values.
20. *Last editing run (Sterling, 2027-01-01).* Writing fixes from the audit
   (shorter sentences, "cables or tendons", a definition of
   "tensegrity-inspired"); no number, result or caveat changed, and
   references 34 to 38 are renumbered. The abstract's corny7 sentence is
   shorter (165 words). The replicate plates' job settings in Bambu's cloud
   give PLA 220 °C and TPU 235 °C, not the planned 226 and 236 °C
   (Supplementary Note 11, Table 2; byu-vcl issue 623); batch 4's own
   settings were not archived, so they may differ.
21. *JMI's LaTeX template (2027-01-01).* Same text, in the journal's template.



**What each of you needs to confirm** (the 4 pm fallbacks in
`submission/fallbacks.md` are applied, and no violet text is left)

- **Everyone:** read the PDF and say you approve submission and a ChemRxiv
  preprint under CC BY 4.0; check your roles; answer what you can of the reviewer questions at the end of
  `submission/reviewer-read.md`. So far Sterling, Jinkwan, Marcus and
  Justin have approved the submission in writing (PR #151); Audrey is still
  editing, and Jeff has not approved it.
- **Everyone, Supplementary Materials 2** (`ai-history/ai-history.pdf`): fill
  in your "not recorded" rows listed in `ai-history/README.md`, and check the
  paraphrases of your notes on outside feedback (its Section 4.4: Marcus
  five, Audrey two, Sterling one, and the review quoted in Sterling's
  prompt S823).
- **Marcus:** your answers are all in (item 15), and you approved the
  submission. Check the materials sentence in Section 2.1 (item 19).
  Not blocking: say whether you also approve the ChemRxiv
  preprint, and ask Jinkwan to weigh amdjwm when he is next on campus.
- **Audrey:** your answers (item 17) and your edits to pp. 1 to 8 (item 19)
  are in, and the corny7 sentence you asked about is shorter (item 20).
  Still open: your approval (Sterling has frozen the text). Your
  Validation role (you printed the replicate plates) is plain text under
  the fallback; say if it is wrong.
- **Jinkwan:** your answers are all in (item 16), and you approved the
  submission. Not blocking: batch 3's Bambu Studio project (item 19), the
  ChemRxiv preprint, weighing amdjwm.
- **Justin:** you approved the manuscript (PR #151, 2027-01-01), and your
  ORCID iD is now in the form, the ChemRxiv guide, the Word copy and
  `CITATION.cff`. Not blocking: say if any of your roles (plain text under
  the fallback; evidence in `submission/credit-draft.md`) is wrong, and
  whether you also approve the ChemRxiv preprint. The video is now only in
  Section 2.3 and Supplementary Note 8, with no reading about stiffness, as
  your report advised.
- **Jeff:** approve the submission; confirm the ORCID iD
  0000-0001-8427-0494 (the form gives it as your public record does); your
  roles (conceptualization, resources, supervision, funding acquisition);
  agreement to JMI as co-corresponding author. Sterling confirmed the
  funder sentence.
- **Sterling:** whether to wait for Audrey's and Jeff's approvals;
  submit now, or wait for a corny7 re-test; a
  Zenodo version holding every cited commit; ChemRxiv only after arXiv
  confirms the withdrawal; J. E. Florez-Coronel's e-mail for the form;
  Xavier Zaitzeff's agreement to be named in the Acknowledgments, if he has
  not given it yet (JMI asks for it).
