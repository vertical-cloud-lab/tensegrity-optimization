# Supplementary Materials 2: history of the AI prompts and posted outputs

This folder holds the second Supplementary Materials file of the *Journal of
Materials Informatics* submission: a history of the prompts given to AI tools
in this project and the outputs they posted, built from public records by the
committed scripts below.

It is a history of prompts and posted outputs, not a set of complete session
logs. The full Claude Code transcripts (tool calls and reasoning) are not in a
public archive, the GitHub Copilot coding-agent session logs were not
archived, and local command-line sessions left only their commits.

## Files

| File | What it is |
|---|---|
| [`ai-history.pdf`](ai-history.pdf) | Supplementary Materials 2 (390 pages): summary and history, session table, every prompt word for word, what is missing |
| [`ai-history-outputs.html`](ai-history-outputs.html) | Companion file: every posted output in full, one section per row (`#S001` ...), searchable in a browser |
| [`checks.md`](checks.md) | Result of `check_history.py`: coverage, exact text, link form, live links, privacy, quotations, style |
| [`changes-needed.md`](changes-needed.md) | The edits this file needed in the manuscript, SI, submission form, README and co-author summary: listed while another run was editing those files, and made once it had finished |
| `data/sessions.csv` | The session table, one row per session |
| `data/prompts.jsonl` | Each row's prompt (exact text, and the first version if it was edited), output references and work events |
| `data/counts.json` | Every number quoted in the PDF |
| `data/post-archive.jsonl` | Items posted on GitHub after the archive version (marked "pending") |
| `data/edison-tasks.jsonl` | The Edison tasks found on every branch, with query and answer |
| `data/commits.tsv`, `data/session-commits.tsv`, `data/pr-heads.tsv` | Commits of every branch, each session's own commits, pull-request branches |
| `figures/*.svg` | Figures 1 and 2 |
| `text/*.html` | The hand-written sections, with `{{name}}` placeholders filled from the records |

## Sources

- The Zenodo archive of this repository's GitHub conversations, version DOI
  [10.5281/zenodo.25544642](https://doi.org/10.5281/zenodo.25544642) (all
  versions: [10.5281/zenodo.25422314](https://doi.org/10.5281/zenodo.25422314)),
  file `conversations-2026.jsonl.gz`, collected up to 2026-12-22.
- Items posted on GitHub after that version, fetched from the GitHub API and
  marked "pending" until a new archive version holds them.
- The Edison Scientific task files on every branch of the repository (mostly
  in `edison-trajectories/`).
- The Copilot CLI session export at the repository root, the inventory of
  tools in [`../../manuscript/AI-USE.md`](../../manuscript/AI-USE.md), and the
  commits and commit trailers of every branch.

## Rebuild

From the repository root, with Python 3 (matplotlib and PyMuPDF), `gh`,
`git`, `jq` and headless Chrome:

```bash
mkdir -p /tmp/zen && curl -sL https://zenodo.org/api/records/25544642/files/conversations-2026.jsonl.gz/content -o /tmp/zen/c.jsonl.gz
python3 -I jmi/ai-history/fetch_post_archive.py /tmp/zen/c.jsonl.gz jmi/ai-history/data/post-archive.jsonl
bash jmi/ai-history/export_commits.sh /tmp/mirror jmi/ai-history/data/commits.tsv
python3 -I jmi/ai-history/export_session_commits.py /tmp/zen/c.jsonl.gz /tmp/mirror
python3 -I jmi/ai-history/export_edison.py /tmp/mirror jmi/ai-history/data/edison-tasks.jsonl
python3 -I jmi/ai-history/build_history.py /tmp/zen/c.jsonl.gz
PYTHON=python3 bash jmi/ai-history/make_pdf.sh
python3 -I jmi/ai-history/check_history.py /tmp/zen/c.jsonl.gz --live
```

## Looking up a record

Zenodo cannot link to one comment, so each row's permalink gives the version
DOI, the file name and the record `id` (for a comment, the number at the end
of its GitHub link). This prints the archived record (tested 2026-12-30):

```bash
curl -sL https://zenodo.org/api/records/25544642/files/conversations-2026.jsonl.gz/content | gunzip | jq -sc 'map(select(.id == 4028660275)) | max_by(.captured) | {kind, url, user, created_at, body}'
```

## Counts

Computed by `build_history.py` (all in `data/counts.json`):

| Tool | Sessions | Access routes |
|---|--:|---|
| Claude Code | 482 | GitHub Action 462; local command line, known only from commits, 20 person-days |
| GitHub Copilot | 283 | coding agent 264; code review 15; Autofix 2; command line 2 |
| Edison Scientific | 98 | literature and data-analysis jobs |
| **All** | **863** | 2026-02-26 to 2026-12-30 |

- By person: S. G. Baird 643, M. E. Madsen 115, J. Han 51, A. K. Christiansen 13, J. Bal 11, not recorded 30 (PDF Table 5).
- By month: Feb 2, Mar 29, Apr 9, May 206, Jun 100, Jul 180, Aug 184, Sep 55, Oct 46, Nov 32, Dec 20 (PDF Table 4).
- 808 sessions have a prompt in the record, given word for word; the posted outputs run to 6.8 million characters.
- 552 sessions made commits, and 99 have a commit in the history of main, the manuscript branch or the JMI branch.

## Gaps

PDF Section 5 states them in full. In short:

- No full session logs: Claude Code transcripts are not public, Copilot coding-agent logs were not archived, and 20 person-days of local Claude Code work (and 1 of the Copilot command line) left only commits, as did 2 Copilot Autofix sessions.
- No reasons are recorded in any structured form; "not recorded" marks every place for the authors to fill in. For 73 sessions the thread has no later comment by a person.
- 11 sessions whose request is not in the record (S016, S032, S038, S039, S040, S147, S150, S154, S158, S182, S201), mostly Copilot work periods started without a comment.
- 8 Claude Code requests with no reply, 14 runs that ended in an error, 6 that stopped mid-run; 9 failed Copilot sessions and 8 Copilot requests with neither a work period nor a reply.
- 335 sessions with no model in the record: 240 Claude Code sessions (no model trailer on their commits, or no commits), 92 Copilot sessions (Copilot's default model is not recorded) and 3 Edison tasks (no job name in their files).
- 6 Edison tasks with no query in their files, 4 with no answer, and 29 whose submitter the record does not show.
- 7 sessions posted after the archive version (permalink "pending"), including the one that built this file.
- Attachments (images, videos) are in the archive's separate attachments file, not here.

## Rows most in need of an author's input

The record shows the AI making or carrying these decisions with no recorded
human answer (PDF Section 1.6 gives the quotations and links):

- S202 (2026-05-20): variable ranges of the first Sobol batch, chosen by the agent; which designs were removed before printing is not recorded.
- S246 (2026-05-28): the first drop-test analysis asks to confirm the channel map; no confirmation recorded.
- S254 (2026-06-05): DOI check of the bibliography, which the prompt asked to be done manually; no human reply.
- S302 (2026-06-14): references added by Copilot; only an Edison mock review checked them.
- S338 and S506 (2026-06-27, 2026-07-30): the 250 cm³ envelope limit and the fixed mass of 30.95 g, both in the JMI manuscript; no reason recorded.
- S463 (2026-07-21): the rule of discarding two warm-up drops, in the JMI manuscript; no decision recorded.
- S597 (2026-08-21): the rebound energy objective and its flagged multiply-or-divide question; no answer recorded.
- S599 and S675 (2026-08-21 to 25): Edison's advice on objectives and noise; no acceptance or rejection recorded.
- S630 (2026-08-22): the paper's title, as Edison proposed it; no comment recorded.
- S699 and S749 (2026-08-26, 2026-09-23): the simulation benchmark the JMI text cites, and a report that some simulation rosters used unprinted geometry; no reply recorded.
- S729 (2026-09-15): drop counts per session flagged for human verification; no check recorded.
- S808 and S819 (2026-10-29 to 2026-11-05): the name "mass-weighted rebound index" and the merge of PRs #125 to #127.
- S816 (2026-11-05): PRs #119, #120, #122 and #123 merged by Claude with no human review recorded.
- S839 (2026-11-27): two nonexistent references replaced; the authors were asked to confirm the replacements.
- S842 (2026-11-28): contacts and suggested reviewers; the JMI package includes a reviewer list.
- S855 (2026-12-20): drop-tower operating limits set by the AI; J. R. Hill's agreement not recorded.
- S860 (2026-12-29): the JMI abstract and conclusions rewritten around the results check; M. E. Madsen's answers softened the claim (S862) and S. G. Baird kept the softer wording (S863), but whether to wait for a new test of the best design is still open.

Everywhere else, "not recorded" in the table marks what the authors may fill
in: what a person checked or changed, and why an output was kept.
