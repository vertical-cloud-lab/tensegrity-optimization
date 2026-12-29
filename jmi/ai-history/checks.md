# Checks of the AI history (Supplementary Materials 2)

Run by `check_history.py` on the build of 2026-12-29. All checks passed.

## 1. Every session in the records has a row

- requests mentioning @claude (people's comments, reviews, issues): 460 in the records, 460 with a row
- requests mentioning @copilot (outside code spans): 216 in the records, 216 with a row
- Claude Code replies (claude[bot] comments): 456 in the records, 456 with a row
- Copilot coding-agent replies: 233 in the records, 233 with a row
- Copilot code reviews: 15 in the records, 15 with a row
- Copilot work periods (copilot_work_started events): 258 in the records, 258 with a row
- Edison tasks in edison-trajectories/: 16, 16 with a row
- Rows in the session table: 779; rows in prompts.jsonl: 779

## 2. Prompt text matches the records exactly

- 713 of 713 prompts equal the text of their archived (or pending) record, character for character
- 17 of 17 edited prompts give the first revision exactly as the archive's edit record holds it
- 728 of 728 prompts are printed character for character in the document the PDF is made from
- 728 of 728 prompts are given character for character in the companion file
- PDF text: 40 of 40 randomly chosen prompts are found in the PDF's extracted text (whitespace ignored, since the PDF wraps lines)
- PDF: 273 pages

## 3. GitHub links have the right form

- 1437 of 1437 links in the session table (requests and follow-ups) have the form of their record kind and carry the record's thread number and id
- Rows whose only link is an Actions run: 0

## 4. A random sample of 40 links, checked live on GitHub

- not run (pass --live)

## 5. Credentials, private links and personal details

- Flags left after the allowed list: 0
- Other GitHub repositories linked: 23 (AccelerationConsortium/ac-dev-lab, BerkeleyExpertSystemTechnologiesLab/ultra-spine-simulations, Bloodevil/sony_camera_api, NASA-Tensegrity-Robotics-Toolkit/NTRTsim, actions/runner-images, anthropics/claude-code-action, bambulab/BambuStudio, facebook/Ax, jdesfossez/sony-remote, jim-easterbrook/python-gphoto2, mikedh/trimesh, orgs/community, pytorch/botorch, sgbaird/byu-mentored-research-tensegrity, sgbaird/cringe-filter, storborg/sonypy, user-attachments/assets, user-attachments/files, vertical-cloud-lab/BambuStudio, vertical-cloud-lab/byu-mentored-research-tensegrity, vertical-cloud-lab/byu-vcl, vertical-cloud-lab/powder-doser, vertical-cloud-lab/tenseg...); each was checked to be public or a redirect to this repository when this file was built
- Records changed by the extra redactions in redactions.tsv: 2

## 6. No em or en dashes in the hand-written text

- Files with an em or en dash: none
