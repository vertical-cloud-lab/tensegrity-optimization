# Checks of the AI history (Supplementary Materials 2)

Run by `check_history.py` on the build of 2026-12-29. FAILED: live links

## 1. Every session in the records has a row

- requests mentioning @claude (people's comments, reviews, issues): 460 in the records, 460 with a row
- requests mentioning @copilot (outside code spans): 216 in the records, 216 with a row
- Claude Code replies (claude[bot] comments): 456 in the records, 456 with a row
- Copilot coding-agent replies: 233 in the records, 233 with a row
- Copilot code reviews: 15 in the records, 15 with a row
- Copilot work periods (copilot_work_started events): 258 in the records, 258 with a row
- Edison tasks in the task files of every branch (data/edison-tasks.jsonl): 98, 98 with a row; the 16 tasks in this branch's edison-trajectories/ are all among them: True
- Rows in the session table: 861; rows in prompts.jsonl: 861

## 2. Prompt text matches the records exactly

- 92 of 92 Edison queries equal the query in the task files (after redaction), character for character
- 713 of 713 prompts equal the text of their archived (or pending) record, character for character
- 17 of 17 edited prompts give the first revision exactly as the archive's edit record holds it
- 805 of 805 prompts are printed character for character in the document the PDF is made from
- 805 of 805 prompts are given character for character in the companion file
- PDF text: 40 of 40 randomly chosen prompts are found in the PDF's extracted text (whitespace ignored, since the PDF wraps lines)
- PDF: 388 pages

## 3. GitHub links have the right form

- 1519 of 1519 links in the session table (requests and follow-ups) have the form of their record kind and carry the record's thread number and id
- Rows whose only link is an Actions run: 0

## 4. A random sample of 40 links, checked live on GitHub

- 0 of 40 sampled links resolve: the GitHub API returns the record with exactly this html_url, and the page loads (HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/95#issuecomment-5185791678 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/41#issuecomment-7237140148 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-6670196820 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/89#issuecomment-5077792728 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/18#issuecomment-4860816453 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-4759514616 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102#issuecomment-5373706362 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102#issuecomment-5484447933 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-5400970621 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/88#issuecomment-5079408818 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/33#issuecomment-5401720049 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4858632045 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/34 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/66#issuecomment-4525952338 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/96#issuecomment-5318899422 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-6391665884 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/84#issuecomment-5012682841 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/84#issuecomment-5013287240 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-4693797511 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/84#issuecomment-5333286969 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/24#issuecomment-4520542433 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4409344661 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/102#issuecomment-5404745870 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/56#issuecomment-4462201147 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-5374805905 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4849396543 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67#issuecomment-4837294283 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4513722886 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/91#issuecomment-5137903038 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/84#issuecomment-5011988958 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4513139347 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/35#issuecomment-4900870645 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/44 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/67#issuecomment-4961982027 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/100#issuecomment-5402569107 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/20#issuecomment-4427985200 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/139#issuecomment-7144918793 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/pull/76#issuecomment-7183700521 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/105#issuecomment-5431527750 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)
  - FAIL: https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/1 (API html_url '{\n  "message": "Bad credentials",\n  "documentation_url": "https://docs.github.com/rest",\n  "status": "401"\n}', page HTTP 200)

## 5. Credentials, private links and personal details

- Flags left after the allowed list: 0
- Other GitHub repositories linked: 23 (AccelerationConsortium/ac-dev-lab, BerkeleyExpertSystemTechnologiesLab/ultra-spine-simulations, Bloodevil/sony_camera_api, NASA-Tensegrity-Robotics-Toolkit/NTRTsim, actions/runner-images, anthropics/claude-code-action, bambulab/BambuStudio, bu-shapelab/gcs, facebook/Ax, jdesfossez/sony-remote, jim-easterbrook/python-gphoto2, mikedh/trimesh, orgs/community, pytorch/botorch, sgbaird/byu-mentored-research-tensegrity, sgbaird/cringe-filter, storborg/sonypy, user-attachments/assets, user-attachments/files, vertical-cloud-lab/BambuStudio, vertical-cloud-lab/byu-mentored-research-tensegrity, vertical-cloud-lab/byu-vcl, vertical-cloud-lab/powder-doser)
  - checked live: every one loads without signing in (HTTP 200, after any redirect)
- Records changed by the extra redactions in redactions.tsv: 2

## 6. Quotations in the history text are exact

- 117 of 117 quoted passages are found word for word in the records; 113 of them link to the comment, review, issue or pull request they quote, and each of those is found in that item

## 7. No em or en dashes in the hand-written text

- Files with an em or en dash: none
