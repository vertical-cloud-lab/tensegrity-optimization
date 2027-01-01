# Supplementary Materials 2: history of the AI prompts, posted outputs and technical discussion

This folder holds the second Supplementary Materials file of the *Journal of
Materials Informatics* submission: a history of the prompts given to AI tools
in this project and the outputs they posted, and of the team's own technical
discussion on GitHub (every post by a person on the project's issues and pull
requests), built from public records by the committed scripts below.

License: CC BY 4.0, like the paper's data and figures, except that posts by
people who are not authors of the paper (the lab members ronnie-guymon and
timothy-commins) remain their own, as does anything quoted from people
outside the team; neither is covered by that license. The PDF says so on
its title page and the companion file in its opening paragraph; the
repository's [`LICENSES.md`](../../LICENSES.md) gives the terms.

It is a history of prompts, posted outputs and the team's posts, not a set of
complete session logs. The full Claude Code transcripts (tool calls and
reasoning) are not in a public archive, the GitHub Copilot coding-agent
session logs were not archived, and local command-line sessions left only
their commits.

## Files

| File | What it is |
|---|---|
| [`ai-history.pdf`](ai-history.pdf) | Supplementary Materials 2 (410 pages): summary and history, session table, every prompt word for word (except the outside review quoted in S823, which is paraphrased), a guide to the technical discussion with an index of its threads (Section 4), what is missing |
| [`ai-history-outputs.html`](ai-history-outputs.html) | Companion file (10.7 MB), searchable in a browser. Part 1: every posted output in full, one section per row (`#S001` ...). Part 2: the technical discussion, every post by a person thread by thread in date order (`#T134` for a thread, `#D` and the record id for a post) |
| [`checks.md`](checks.md) | Result of `check_history.py`: coverage, exact text (with the one listed exception, S823), link form, live links, privacy, quotations, style, for Part 2 coverage, exact text, paraphrases and links, and that no passage of the outside review quoted in S823 is left in any file here |
| [`changes-needed.md`](changes-needed.md) | The edits this file needs in the manuscript, SI, submission form, README and co-author summary, listed while another run was editing those files: items 1 to 13 were made once it had finished; items 14 to 19, for the new title of 2026-12-30, are still to be made |
| `data/sessions.csv` | The session table, one row per session |
| `data/prompts.jsonl` | Each row's prompt as Section 3 gives it (exact text, and the first version if it was edited; for S823, with the quoted outside review paraphrased), output references and work events |
| `data/counts.json` | Every number quoted in the PDF |
| `data/discussion.jsonl` | One line per post by a person: entry of Part 2 (word for word or paraphrased) or left out with the reason, its link, permalink and prompt rows |
| `data/paraphrased.tsv` | The entries of Part 2 given as a paraphrase because they report feedback from outside the team, with the person and the paraphrase (PDF Table 8) |
| `data/paraphrased-prompts.tsv` | The paraphrases that replace, block by block, the outside review quoted in the one prompt that quotes outside feedback (S823), in Section 3 and Part 1; `check_history.py` allows this listed exception and no other |
| `data/post-archive.jsonl` | Items posted on GitHub after the archive version (marked "pending") |
| `data/edison-tasks.jsonl` | The Edison tasks found on every branch, with query and answer |
| `data/commits.tsv`, `data/session-commits.tsv`, `data/pr-heads.tsv` | Commits of every branch, each session's own commits, pull-request branches |
| `figures/*.svg` | Figures 1 and 2 |
| `text/*.html` | The hand-written sections, with `{{name}}` placeholders filled from the records |
| `redactions.tsv` | The redactions this history adds to the archive's own, with the reason for each rule |
| `discussion.py` | The rule for Part 2 (what is an entry, what is left out) and its data, used by `build_history.py` and `check_history.py` |

## Sources

- The Zenodo archive of this repository's GitHub conversations, version DOI
  [10.5281/zenodo.25544642](https://doi.org/10.5281/zenodo.25544642) (all
  versions: [10.5281/zenodo.25422314](https://doi.org/10.5281/zenodo.25422314)),
  file `conversations-2026.jsonl.gz`, collected up to 2026-12-22.
- Items posted on GitHub after that version, fetched from the GitHub API and
  marked "pending" until a new archive version holds them. The last fetch,
  at 16:24 UTC on 2026-12-31 (9:24 am Mountain Standard Time), is the cutoff
  of the current build: anything posted after it is not in the PDF or the
  companion file, which both state the time.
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
| Claude Code | 501 | GitHub Action 481; local command line, known only from commits, 20 person-days |
| GitHub Copilot | 283 | coding agent 264; code review 15; Autofix 2; command line 2 |
| Edison Scientific | 98 | literature and data-analysis jobs |
| **All** | **882** | 2026-02-26 to 2026-12-31 |

- By person: S. G. Baird 655, M. E. Madsen 118, J. Han 55, A. K. Christiansen 13, J. Bal 11, not recorded 30 (PDF Table 5).
- By month: Feb 2, Mar 29, Apr 9, May 206, Jun 100, Jul 180, Aug 184, Sep 55, Oct 46, Nov 32, Dec 39 (PDF Table 4).
- 827 sessions have a prompt in the record, given word for word, except that the outside review quoted in S823 is paraphrased; the posted outputs run to 7.2 million characters.
- 565 sessions made commits, and 99 have a commit in the history of main, the manuscript branch or the JMI branch.

## Technical discussion (Part 2 of the companion file)

The rule: every issue and pull request description, comment, review comment
and review whose author is a person is an entry, with two exceptions: (a) an
empty post, with no text once whitespace is trimmed (an issue or pull request
counts its title), and (b) a purely automatic post from a person's account,
whose text GitHub or a tool generated with nothing written by the person,
decided one by one from the record. Posts by AI tools appear in their place
as one-line pointers to their sessions in Part 1. Entries that report feedback
from people outside the team (e-mails, meeting notes, a review passed on by a
team member) are given as a short paraphrase with the GitHub link instead of
the full text; the team, for this purpose, is the six authors and the lab
members ronnie-guymon and timothy-commins. The one such post that is also a
prompt (S823, which quotes J. E. Florez-Coronel's review point by point) is
given in Section 3 and Part 1 with S. G. Baird's own words word for word and
each quoted block replaced by its paraphrase in `data/paraphrased-prompts.tsv`.
A search of the archive, the pending items and the Edison task files found no
other passage of the review seven or more words long (only its author's name
and affiliation), and `check_history.py` (check 12) confirms that none is left
in any file of this folder.

| Kind of post | Posts by people | Entries | of them prompts | paraphrased | Left out: empty | Left out: automatic |
|---|--:|--:|--:|--:|--:|--:|
| Issue descriptions | 67 | 67 | 50 | 0 | 0 | 0 |
| Pull request descriptions | 30 | 29 | 0 | 0 | 0 | 1 |
| Comments | 1039 | 1039 | 675 | 8 | 0 | 0 |
| Review comments | 56 | 56 | 30 | 0 | 0 | 0 |
| Reviews | 17 | 7 | 4 | 0 | 10 | 0 |
| **All** | **1209** | **1198** | **759** | **8** | **10** | **1** |

- 1198 entries in 137 threads (67 issues, 70 pull requests), from 2026-03-09 to 2026-12-31, by 8 people: 759 prompts (also in Section 3 and Part 1) and 439 other posts.
- Left out: 10 empty reviews, whose text is all in their review comments (which are entries), and 1 automatic post, the description that the Claude Code GitHub app's installer wrote for its own pull request (#77).
- 49 entries say in their own text that Claude Code wrote them (26 pull request descriptions, 22 comments, 1 issue); they are kept and marked, since a person posted them. 108 entries were edited after posting (the latest captured text is given); 32 were posted after the archive version.
- 8 entries are paraphrased (PDF Table 8 and `data/paraphrased.tsv`), for the authors to check. The 18 empty review records of the Copilot coding agent, which belong to no session, are not shown.

## Gaps

PDF Section 6 states them in full. In short:

- No full session logs: Claude Code transcripts are not public, Copilot coding-agent logs were not archived, and 20 person-days of local Claude Code work (and 1 of the Copilot command line) left only commits, as did 2 Copilot Autofix sessions.
- No reasons are recorded in any structured form; "not recorded" marks every place for the authors to fill in. For 75 sessions the thread has no later comment by a person.
- 11 sessions whose request is not in the record (S016, S032, S038, S039, S040, S147, S150, S154, S158, S182, S201), mostly Copilot work periods started without a comment.
- 8 Claude Code requests with no reply, 14 runs that ended in an error, 6 that stopped mid-run; 9 failed Copilot sessions and 8 Copilot requests with neither a work period nor a reply.
- 338 sessions with no model in the record: 243 Claude Code sessions (no model trailer on their commits, or no commits), 92 Copilot sessions (Copilot's default model is not recorded) and 3 Edison tasks (no job name in their files).
- 6 Edison tasks with no query in their files, 4 with no answer, and 29 whose submitter the record does not show.
- 26 sessions posted after the archive version (permalink "pending"), including the last one, S882, the final round before submission, which built this version of the file and whose reply was still being written when the record was fetched.
- Redactions added to the archive's own (`redactions.tsv`, applied to prompts, outputs and Part 2 alike): 11 Box links, 3 Slack message links, 1 meeting-transcript link and 2 links to a private repository (each "[REDACTED private link]"), 1 chatbot share link, 2 access tokens in the unsubscribe links of quoted notification e-mails, and 1 student's grade point average.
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
- S860 (2026-12-29): the JMI abstract and conclusions rewritten around the results check; M. E. Madsen's answers softened the claim (S862) and S. G. Baird kept the softer wording (S863); on 2026-12-31 he set the submission for that day (S882), without a new test of the best design.
- S865 (2026-12-30): the 8 paraphrases of feedback from outside the team in Part 2 (PDF Table 8), written by the AI in place of the full text, and the choice of posts left out; the authors should check that each paraphrase is fair and that no other post needs the same treatment. The same applies to the paraphrases that replace the review quoted in S823 (`data/paraphrased-prompts.tsv`, added on 2026-12-31 at S. G. Baird's request).

Everywhere else, "not recorded" in the table marks what the authors may fill
in: what a person checked or changed, and why an output was kept.
