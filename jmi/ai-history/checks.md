# Checks of the AI history (Supplementary Materials 2)

Run by `check_history.py` on the build of 2026-12-31. All checks passed.

## 1. Every session in the records has a row

- requests mentioning @claude (people's comments, reviews, issues): 481 in the records, 481 with a row
- requests mentioning @copilot (outside code spans): 216 in the records, 216 with a row
- Claude Code replies (claude[bot] comments): 477 in the records, 477 with a row
- Copilot coding-agent replies: 233 in the records, 233 with a row
- Copilot code reviews: 15 in the records, 15 with a row
- Copilot work periods (copilot_work_started events): 258 in the records, 258 with a row
- Edison tasks in the task files of every branch (data/edison-tasks.jsonl): 98, 98 with a row; the 16 tasks in this branch's edison-trajectories/ are all among them: True
- Rows in the session table: 882; rows in prompts.jsonl: 882

## 2. Prompt text matches the records exactly

- 92 of 92 Edison queries equal the query in the task files (after redaction), character for character
- 733 of 733 prompts equal the text of their archived (or pending) record, character for character
- 17 of 17 edited prompts give the first revision exactly as the archive's edit record holds it
- Listed exceptions (PROMPT_EXCEPTIONS in this script, data/paraphrased-prompts.tsv): 1; no other prompt may differ from its record
  - S823 (record 6772622592): 9 quoted blocks of feedback from Juan E. Florez-Coronel (PhD student, Mechanical Engineering, Texas A&M University), each replaced by its listed paraphrase; every other line equals the record character for character: yes
- 826 of 826 prompts are printed character for character in the document the PDF is made from
- 826 of 826 prompts are given character for character in the companion file
- In both, the listed exception (S823) is given as in data/prompts.jsonl, under a note that its quoted feedback from outside the team is paraphrased
- PDF text: 40 of 40 randomly chosen prompts are found in the PDF's extracted text (whitespace ignored, since the PDF wraps lines)
- PDF: 410 pages

## 3. GitHub links have the right form

- 1557 of 1557 links in the session table (requests and follow-ups) have the form of their record kind and carry the record's thread number and id
- Rows whose only link is an Actions run: 0

## 4. A random sample of 40 links, checked live on GitHub

- 40 of 40 sampled links resolve: the GitHub API returns the record with exactly this html_url, and the page loads (HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/94#issuecomment-5766450686 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-5374805905 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-5894744398 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/97#issuecomment-5403849500 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/89#issuecomment-5066113181 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/18#issuecomment-4408570317 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-4462016260 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102#issuecomment-5373255344 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102#issuecomment-5404779796 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-4760173539 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/87 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-4760877672 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4514072758 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/29 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/45#issuecomment-4427442406 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/95#issuecomment-6760842785 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-5383654477 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/81#issuecomment-4963637344 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/82#issuecomment-4973589580 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67#issuecomment-4963651421 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/84#issuecomment-5012298687 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/20#issuecomment-4687523595 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-5398390213 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102#issuecomment-5403710973 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/39#issuecomment-4461634131 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4896524136 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4511036510 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/66#issuecomment-5054368462 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4445480059 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/90 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/8#discussion_r2928679503 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4409363234 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4813807071 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/38 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67#issuecomment-4837776140 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/100#issuecomment-5363454733 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/18#issuecomment-4860690887 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/121#issuecomment-6755902520 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-6101511107 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/105#issuecomment-5431527750 (API html_url matches, page HTTP 200)

## 5. Credentials, private links and personal details

- Flags left after the allowed list: 0
- Other GitHub repositories linked: 27 (AccelerationConsortium/ac-dev-lab, BerkeleyExpertSystemTechnologiesLab/ultra-spine-simulations, Bloodevil/sony_camera_api, NASA-Tensegrity-Robotics-Toolkit/NTRTsim, actions/runner-images, anthropics/claude-code-action, bambulab/BambuStudio, bu-shapelab/gcs, facebook/Ax, jdesfossez/sony-remote, jim-easterbrook/python-gphoto2, mikedh/trimesh, notifications/unsubscribe-auth, orgs/community, orgs/vertical-cloud-lab, pytorch/botorch, sgbaird/byu-mentored-research-tensegrity, sgbaird/cringe-filter, storborg/sonypy, user-attachments/assets, user-attachments/files, vertical-cloud-lab/BambuStudio, vertical-cloud-lab/byu-mentored-research-tensegrity, vertical-cloud-lab/byu-vcl, vertical-cloud-lab/digital-alloy-lab, vertical-cloud-lab/powder-doser, vertical-cloud-lab/robot-arms)
  - checked live: every one loads without signing in (HTTP 200, after any redirect)
- Records changed by the extra redactions in redactions.tsv: 15

## 6. Quotations in the history text and the discussion guide are exact

- text/history.html: 121 of 121 quoted passages are found word for word in the records; 117 of them link to the comment, review, issue or pull request they quote, and each of those is found in that item
- text/discussion.html: 2 of 2 quoted passages are found word for word in the records; 2 of them link to the comment, review, issue or pull request they quote, and each of those is found in that item

## 7. No em or en dashes in the hand-written text

- Files checked: 17 (text/, README.md, redactions.tsv, data/paraphrased.tsv, discussion.py and build_history.py, whose labels and notes are printed)
- Files with an em or en dash: none

## 8. Part 2: every post by a person is an entry or is listed as left out

- Posts by people in the record (issue and pull request descriptions, comments, review comments and reviews): 1209; entries in Part 2: 1198 (1190 word for word, 8 as a paraphrase); listed as left out: 11 (automatic: 1, empty: 10)
- Entry blocks in Part 2: 1198, all of them read by this check: True
- Posts by people that are neither an entry nor listed as left out: none
- Posts both an entry and listed as left out: none
- Entries or left-out rows that are not posts by people in the record: none
- Every post left out meets its reason (empty: no text once whitespace is trimmed, an issue or pull request counting its title; automatic: decided one by one and listed in discussion.AUTOMATIC, and not empty): yes
- Entries with no text: none
- Entries marked as prompts: 759; posts by people that are a request of a session row in data/prompts.jsonl: 759; entries whose mark differs from the rows that hold them: none
- Thread sections: 137; entries and AI-post lines out of date order, or in the wrong thread: none
- Counts by kind (records, entries, prompts, paraphrased, left out as empty, left out as automatic), all kinds: [1209, 1198, 759, 8, 10, 1]; Table 6 of the PDF, its source and data/counts.json give the same numbers for every kind: yes
- Threads with entries: 137; the entries and prompts of each agree in the thread headings, Part 2's list of threads, Table 7 of the PDF's source and the PDF text (137 of 137 rows found whole): yes

## 9. Part 2: entries given word for word equal their records

- 1190 of 1190 entries given word for word equal the latest captured text of their record (after the redactions of redactions.tsv), character for character
- Entries whose header does not give the record's author, time (UTC) and Zenodo id (or "pending" for a post made after the archive version): none
- Entries marked as edited exactly when the archive holds edit records for them: yes

## 10. Part 2: entries given as a paraphrase

- Entries given as a paraphrase: 8; rows in data/paraphrased.tsv: 8; rows that are not such an entry: none
- Each has its GitHub link, the record's kind, thread, date and author in data/paraphrased.tsv, that row's paraphrase (with no quotation marks) in Part 2, and a row in Table 8 of the PDF: yes

## 11. Part 2 and Section 4: links and anchors

- 1346 of 1346 links of Part 2 (entries, thread headings, posts left out) have the form of their record kind and carry the record's thread number and id
- 207 of 207 GitHub links in Section 4 of the PDF point to a record that exists (comment, review comment or review with its own thread; issue or pull request of the right kind) or to a file or commit
- Anchors linked: 889 within the companion file and 1027 from the PDF; anchors that do not exist: none
- Live: 20 of 20 randomly chosen links of entries that are not prompts resolve (the GitHub API returns the record with exactly this html_url, and the page loads)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/41#issuecomment-4662814977 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/86#issuecomment-5052025749 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/70#issuecomment-4619501130 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4522905787 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/51#issuecomment-5208632468 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67#issuecomment-4938319387 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/66#issuecomment-4546383138 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/98#issuecomment-5398350234 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-4500844340 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/66#issuecomment-4672173093 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4963751263 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67#issuecomment-4837849805 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/90#issuecomment-5210157410 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/112 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/46#issuecomment-4870276729 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/98#issuecomment-5401376540 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/20#discussion_r3383442446 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/52#issuecomment-5062717542 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/97#issuecomment-5219838882 (API html_url matches, page HTTP 200)
  - ok: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/148 (API html_url matches, page HTTP 200)

## 12. Outside feedback quoted in a prompt is not reproduced anywhere

- Runs of 7 words taken from the quoted blocks of the listed exception: 457; files searched: 29 (the companion file, the PDF's source and text, README.md, data/ and text/)
- Runs found in a published file: none
