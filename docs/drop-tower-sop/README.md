# Drop tower SOP (CB 152A), revision 0.2 review draft

Files for the drop tower standard operating procedure review in
[issue #115](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/115).
The starting point is the reviewed draft attached to that issue on 2026-12-18
(`Drop Tower SOP Draft.docx`, with comments and tracked changes from Justin Bal,
Marcus Madsen and Jinkwan Han).

**Update, 2026-12-19:** the drop tower is now booked by time slot, so several
people can use it on the same day, and a whole day can still be booked. "Booking
the drop tower" in section 4 is rewritten for this as tracked changes by
"Claude" dated 2026-12-19, with one comment listing what to confirm. Two other
places that assumed whole-day booking changed to match (the booking line in
checklist 1.1, and "at the end of the day" in section 9.3), and section 19 has a
revision history line for it. The `.docx` and the preview PDF below include this
update; the copies from 2026-12-18 are at commit
[`1521c6e`](https://github.com/vertical-cloud-lab/tensegrity-optimization/tree/1521c6e/docs/drop-tower-sop).

| File | What it is |
| --- | --- |
| [`drop-tower-sop-rev0.2-review.docx`](drop-tower-sop-rev0.2-review.docx) | The reviewed draft with every reviewer comment and tracked change kept. Claude's suggested changes are tracked changes by the author "Claude", and its answers are replies in the reviewers' comment threads. Open it in Word and use Review > Accept or Reject. |
| [`drop-tower-sop-rev0.2-changes-accepted-preview.pdf`](drop-tower-sop-rev0.2-changes-accepted-preview.pdf) | Preview of the document with every change accepted and the comments hidden, rendered with LibreOffice. The table of contents in it still shows the old headings (update the field in Word). The 2026-12-19 update did not move anything to a different page, so the page numbers in the numbers-to-check list still apply. |
| [`drop-tower-sop-rev0.2-numbers-to-check.pdf`](drop-tower-sop-rev0.2-numbers-to-check.pdf) ([`.docx`](drop-tower-sop-rev0.2-numbers-to-check.docx)) | The summary Marcus asked for in section 9.2: every number in the SOP to double-check with a measurement or a manual, every number still blank, and the other blanks (locations, descriptions, photos and names), each with its section, its page in the preview PDF, and who or what can answer it. |
| [`preview-definitions-with-tracked-changes.png`](preview-definitions-with-tracked-changes.png) | One page of the review copy, rendered with the tracked changes shown. |
| [`preview-booking-with-tracked-changes.png`](preview-booking-with-tracked-changes.png) | "Booking the drop tower" (section 4) after the 2026-12-19 update, rendered with the tracked changes shown. |
| [`safety-key-holder/`](safety-key-holder/) | CAD for the safety key holder in Appendix G: STEP and STL files, the CadQuery script that generates them, and renders. The same model is in Onshape as "Drop tower safety key holder" in the Vertical Cloud Lab company. |
| [`tools/`](tools/) | The Python scripts that applied the tracked changes and comment replies to the `.docx` (lxml, no Word needed), kept so the edits can be traced or re-run on the same draft. [`tools/plan_booking.py`](tools/plan_booking.py) applies the 2026-12-19 booking update to the 2026-12-18 copy. [`tools/numbers-list/`](tools/numbers-list/) builds the numbers-to-check list from the accepted copy. |

## Safety key holder

The two safety keys are Klein 601-6 screwdrivers (3/16 in round shank) with the
tips cut off; the replacement for the one that broke is a Klein 601-10 with the
same shank. The holder is a wall or bench-edge rack: the keys hang shank-down
through two numbered holes with their handles resting on the shelf, so it takes
any shank length and an empty hole shows that a key is missing.

- Size: 120 mm wide, 50 mm deep and 70 mm tall, with about 160 mm (6.5 in) of
  clear space needed under the shelf for the shanks.
- Mounting: two #8 or M4 countersunk screws through the back plate.
- Printing: upside down (top of the shelf on the bed), PLA or PETG, 0.6 mm
  nozzle, 4 walls, 30 % infill.
- To change it, edit the parameters at the top of
  [`keyholder.py`](safety-key-holder/keyholder.py) and run it with CadQuery 2.8:
  `python keyholder.py <output-dir>`.

<img src="safety-key-holder/render-with-keys.jpg" width="260" alt="Safety key holder with both keys in it (rendering; the keys are simplified)">
