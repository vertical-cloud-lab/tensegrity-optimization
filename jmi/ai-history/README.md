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
| [`ai-history.pdf`](ai-history.pdf) | Supplementary Materials 2 (@@PAGES@@ pages): summary and history, session table, every prompt word for word, what is missing |
| [`ai-history-outputs.html`](ai-history-outputs.html) | Companion file: every posted output in full, one section per row (`#S001` ...), searchable in a browser |
| [`checks.md`](checks.md) | Result of `check_history.py`: coverage, exact text, link form, live links, privacy, quotations, style |
| [`changes-needed.md`](changes-needed.md) | Edits the manuscript, SI, submission form, README and co-author summary need for this file |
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
of its GitHub link). This prints the archived record (tested 2026-12-29):

```bash
curl -sL https://zenodo.org/api/records/25544642/files/conversations-2026.jsonl.gz/content | gunzip | jq -sc 'map(select(.id == 4028660275)) | max_by(.captured) | {kind, url, user, created_at, body}'
```

## Counts

@@COUNTS@@

## Gaps

@@GAPS@@

## Rows most in need of an author's input

The record shows the AI making or carrying these decisions with no recorded
human answer (PDF Section 1.6 gives the quotations and links):

@@ROWS@@

Everywhere else, "not recorded" in the table marks what the authors may fill
in: what a person checked or changed, and why an output was kept.
