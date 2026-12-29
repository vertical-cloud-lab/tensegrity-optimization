# Changes the rest of the JMI package needs for Supplementary Materials 2

Listed on 2026-12-29 while another run was still editing the manuscript on
PR #150, so that none of these files was touched until it finished. Each
item says where, what, and why. Line numbers refer to the PR #150 branch at
commit `d143503`.

## `jmi/manuscript.tex`

1. **Use of AI Tools (Section 2.6, `sec:methods:ai`, around line 930).**
   The sentence "Each agent run began from a written request on the
   project's GitHub issues and pull requests, which archive every request
   with its date and order, the agent's reply, and its commits." is not true
   of the local command-line sessions, which left only commits. Replace it
   and the next sentence with:

   > Each agent run started on GitHub began from a written request on the
   > project's issues and pull requests, which are archived with the agent's
   > reply on Zenodo~\citep{tensegrity2026conversations}; local
   > command-line sessions left only their commits. Supplementary
   > Materials~2 gives every request in that record word for word, with the
   > agent's posted reply and the next comment by a person, and the
   > repository file \texttt{manuscript/AI-USE.md} lists the tools (Data
   > Availability Statement).

2. **AI and AI-assisted tools statement (Declarations, around line 1780).**
   The record shows Claude Code commits from local sessions from 2026-09-26
   to 2026-12-28, not only September to October: change "in local
   command-line sessions from September to October 2026" to "in local
   command-line sessions from September to December 2026". Then add, before
   "Section 2.6 describes how we checked this work": "Supplementary
   Materials 2 lists every prompt in the public record, word for word, with
   the tool's posted output." In the same paragraph, the Edison sentence says
   "from May to September 2026"; the task files on the repository's branches
   include two literature tasks created on 2026-02-26 (task ids `1400ca69`
   and `3b9d76b5`, in `edison-trajectories/`, committed in May), so change it
   to "from February to September 2026".

3. **Availability of data and materials (around line 1728).** Add an item:
   "the history of the AI prompts and posted outputs (Supplementary
   Materials 2), built from the Zenodo archive of the repository's GitHub
   conversations~\citep{tensegrity2026conversations} by the scripts in
   `jmi/ai-history/` on the branch `claude/jmi-submission-20261229`".

4. **Supplementary Materials (last section, around line 1820).** Add:
   "Supplementary Materials 2 (\texttt{ai-history.pdf}) is the history of
   the AI prompts and posted outputs behind this study (Section 2.6), with a
   companion file of the outputs in full (\texttt{ai-history-outputs.html})."

5. **Reference.** Add to `jmi/tools/new-refs.bib`, then regenerate
   `jmi/references.bib` with `tools/make_bib.awk`:

   ```bibtex
   @misc{tensegrity2026conversations,
     author       = {{Vertical Cloud Lab}},
     title        = {vertical-cloud-lab/tensegrity-optimization: {GitHub} issue and pull request conversations},
     year         = {2026},
     publisher    = {Zenodo},
     version      = {2026-12-22},
     doi          = {10.5281/zenodo.25544642},
     note         = {All versions: \url{https://doi.org/10.5281/zenodo.25422314}}
   }
   ```

6. Rebuild `manuscript.pdf`, `supplementary.pdf` and `manuscript.docx`.

## `jmi/supplementary.tex`

7. **Opening paragraph (around line 72).** Add one sentence: "A second
   file, Supplementary Materials 2 (\texttt{ai-history.pdf}), gives the
   history of the AI prompts and posted outputs behind this study."

## `jmi/submission/submission-form.md`

8. **AI and AI-assisted tools statement.** The same two edits as item 2, so
   the form matches the manuscript.
9. **Availability of data and materials.** The same item as item 3.
10. **Files to upload.** Add two rows:
    - `../ai-history/ai-history.pdf`: Supplementary Materials 2, the history
      of the AI prompts and posted outputs (388 pages).
    - `../ai-history/ai-history-outputs.html`: its companion file, every
      posted output in full (8.7 MB); upload it if the system takes an HTML
      supplementary file, otherwise as a zip, or point to it in the
      repository.
11. **Counts** line: add "Supplementary Materials 2: 388 pages, 5 tables,
    2 figures; companion HTML file".

## `jmi/README.md`

12. Add a row to "What is here": `ai-history/`, "Supplementary Materials 2:
    the history of the AI prompts and posted outputs, its companion file,
    and the scripts that build and check them".

## `jmi/submission/coauthor-summary.md`

13. Add one line for every author: "Supplementary Materials 2 says 'not
    recorded' wherever the record does not show what a person checked or
    why an output was kept; fill in the rows listed in
    `ai-history/README.md` (rows most in need of an author's input), and
    confirm that sgbaird-alt and sgbaird-yolo are Sterling's accounts."
