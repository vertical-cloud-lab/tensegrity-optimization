# Changes the rest of the JMI package needs for Supplementary Materials 2

Listed on 2026-12-29 while another run was still editing the manuscript on
PR #150, so that none of these files was touched until it finished. Each
item says where, what, and why. Line numbers refer to the PR #150 branch at
commit `d143503`. The edits were tried on a scratch copy of that commit:
the manuscript and Supplementary Materials build without errors or
undefined references (manuscript 33 pages, Supplementary Materials 26
pages), the Word copy builds, and the co-author summary stays on one page.

**Status:** the other run finished at 21:20 UTC on 2026-12-29 (its last
commit is `1ad474c`). Its branch was then merged into this one, and every
item below was made on this branch (PR #151), in the commits whose messages
begin with "JMI:", with the manuscript, Supplementary Materials, Word copy
and co-author summary rebuilt. The reference count in the submission form
became 81: the build at `1ad474c` already had 80, one more than the form
said, and the archive citation adds one.

## `jmi/manuscript.tex`

1. **Use of AI Tools (Section 2.6, `sec:methods:ai`, around line 930).**
   The sentence "Each agent run began from a written request on the
   project's GitHub issues and pull requests, which archive every request
   with its date and order, the agent's reply, and its commits." is not true
   of the local command-line sessions, which left only commits, or of the
   Edison tasks, whose record is their task files; and `AI-USE.md` lists the
   tools rather than indexing the runs. Replace it and the next sentence
   with:

   > Agent runs started on GitHub began from a request on the project's
   > issues and pull requests, which are archived with the agents' posted
   > replies on Zenodo~\citep{tensegrity2026conversations}; the Edison task
   > files are in the repository, and local command-line sessions left only
   > their commits. Supplementary Materials~2 gives every request in that
   > record word for word, with the next comment by a person, and its
   > companion file gives each agent's posted reply in full; the repository
   > file \texttt{manuscript/AI-USE.md} lists the tools (Data Availability
   > Statement).

2. **AI and AI-assisted tools statement (Declarations, around line 1780).**
   - The record shows Claude Code commits from local sessions from
     2026-09-26 to 2026-12-28, not only September to October: change "in
     local command-line sessions from September to October 2026" to "in
     local command-line sessions from September to December 2026".
   - The Edison sentence says "from May to September 2026"; the task files
     on the repository's branches include two literature tasks created on
     2026-02-26 (task ids `1400ca69` and `3b9d76b5`, in
     `edison-trajectories/`, committed on 2026-05-08), so change it to
     "from February to September 2026".
   - Add, before "Section 2.6 describes how we checked this work":
     "Supplementary Materials~2 lists every prompt in the public record,
     word for word, and its companion file gives the tools' posted outputs
     in full."

   The other dates and models in the statement agree with the record:
   Claude Code as a GitHub Action from 2026-06-29; the Copilot coding agent
   from 2026-03-09 to 2026-07-20, mostly with Claude Opus 4.6 to 4.8;
   Copilot Autofix from 2026-03-12 to 2026-05-20 and the Copilot
   command-line interface on 2026-06-09.

3. **Availability of data and materials (around line 1765).** The
   joint-design item ends the list; give it a semicolon and add: "the
   history of the AI prompts and posted outputs (Supplementary
   Materials~2), built from the Zenodo archive of the repository's GitHub
   conversations~\citep{tensegrity2026conversations} by the scripts beside
   it: directory \texttt{jmi/ai-history/} at commit" followed by the commit
   that holds the final build of this folder.

4. **Supplementary Materials (last section).** Add: "Supplementary
   Materials~2 (\texttt{ai-history.pdf}) is the history of the AI prompts
   and posted outputs behind this study (Section~\ref{sec:methods:ai}),
   with a companion file of the outputs in full
   (\texttt{ai-history-outputs.html})."

5. **Reference.** Add to `jmi/tools/new-refs.bib`, then regenerate
   `jmi/references.bib` with the command in the header of
   `tools/make_bib.awk` (which reproduces the committed file exactly before
   the change). The author, title and version are those of the Zenodo
   record:

   ```bibtex
   @misc{tensegrity2026conversations,
     author       = {{Vertical Cloud Lab, Brigham Young University}},
     title        = {vertical-cloud-lab/tensegrity-optimization: {GitHub} issue and
                     pull request conversations},
     howpublished = {Zenodo, version 2026-12-22},
     year         = {2026},
     doi          = {10.5281/zenodo.25544642},
   }
   ```

6. Rebuild `manuscript.pdf`, `supplementary.pdf` and `manuscript.docx`.

## `jmi/supplementary.tex`

7. **Opening paragraph (around line 78).** After "lists the repository's
   contents.", add: "A second file, Supplementary Materials~2
   (\texttt{ai-history.pdf}), gives the history of the AI prompts and
   posted outputs behind this study."

## `jmi/submission/submission-form.md`

8. **AI and AI-assisted tools statement.** The same three edits as item 2,
   so the form matches the manuscript.
9. **Availability of data and materials.** The same item as item 3, with
   the archive's DOI written out.
10. **Files to upload.** Add two rows:
    - `../ai-history/ai-history.pdf`: Supplementary Materials 2, the history
      of the AI prompts and posted outputs (388 pages).
    - `../ai-history/ai-history-outputs.html`: its companion file, every
      posted output in full (8.7 MB); upload it if the system takes an HTML
      supplementary file, otherwise as a zip, or point to it in the
      repository.
11. **Counts** line: the reference count goes up by one (the archive), and
    add "Supplementary Materials 2: 388 pages, 5 tables and 2 figures, with
    a companion HTML file".

## `jmi/README.md`

12. Add a row to "What is here": `ai-history/`, "Supplementary Materials 2:
    the history of the AI prompts and posted outputs, its companion file,
    and the scripts that build and check them".

## `jmi/submission/coauthor-summary.md`

13. Add a bullet under "What each of you needs to confirm": "Everyone,
    Supplementary Materials 2 (`ai-history/ai-history.pdf`, the history of
    the AI prompts and posted outputs): it says 'not recorded' wherever the
    record does not show what a person checked or why an output was kept.
    Fill in your rows among those listed in `ai-history/README.md`."
