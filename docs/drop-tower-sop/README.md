# Drop tower SOP (CB 152A)

**Revision 1.1, 2026-12-31:
[`drop-tower-sop-rev1.1.docx`](drop-tower-sop-rev1.1.docx)** is revision 1.0
with the accelerometer wire protector added ([`wire-protector/`](wire-protector/README.md)).
It has no comments and no tracked changes, and it needs the signatures in
section 19 before use, as revision 1.0 does. Revision 1.0 below is unchanged.

| File | What it is |
| --- | --- |
| [`drop-tower-sop-rev1.1.docx`](drop-tower-sop-rev1.1.docx) | The SOP to release (35 pages). Changes from 1.0: a sentence, procedure step 4, a verification bullet and a stop bullet in section 9.5; Appendix H in the "Secure accelerometer slack" row of Appendix A; the wire protector in the preventive step of the CH5 cable row of Appendix E; the new Appendix H (description and Figure H1); revision 1.1 in section 19, the document control table and the footer; the table of contents rebuilt. |
| [`drop-tower-sop-rev1.1-preview.pdf`](drop-tower-sop-rev1.1-preview.pdf) | The same document rendered with LibreOffice (with Carlito, which has the same letter widths as Calibri). Every heading that was in 1.0 is on the same page as in the 1.0 preview; Appendix H is on pages 34 and 35. |
| [`drop-tower-sop-rev1.1-edits-tracked.docx`](drop-tower-sop-rev1.1-edits-tracked.docx) | Not for release. Revision 1.0 with the 1.1 edits as tracked changes by "Claude", dated 2026-12-31, so each one can be checked or rejected. Its table of contents is still the 1.0 one. |
| [`preview-rev1.1-pages.png`](preview-rev1.1-pages.png) | Pages 19 (section 9.5), 34 and 35 (Appendix H) of the preview. |
| [`preview-rev1.1-tracked-9.5.png`](preview-rev1.1-tracked-9.5.png) | Page 19 of the tracked copy, with the section 9.5 edits shown. |

The 1.1 files are made by [`tools/build_rev1.1.py`](tools/build_rev1.1.py),
which runs [`tools/plan_wire_protector.py`](tools/plan_wire_protector.py) (the
edits, as tracked changes) on an unpacked copy of the 1.0 file, then accepts them
and rebuilds the table of contents with [`tools/finalize.py`](tools/finalize.py)
and [`tools/pages.py`](tools/pages.py):
`python tools/build_rev1.1.py . <work-dir>` from this folder.

## Revision 1.0

**Revision 1.0, 2026-12-20: the release version is
[`drop-tower-sop-rev1.0.docx`](drop-tower-sop-rev1.0.docx).** It has no
comments and no tracked changes. It is the 2026-12-19 review copy below with
every suggested change accepted, every comment removed, and the blanks that were
left filled in from the review comments and project records or removed. It
still needs the signatures in section 19 before use.

| File | What it is |
| --- | --- |
| [`drop-tower-sop-rev1.0.docx`](drop-tower-sop-rev1.0.docx) | The SOP to release (34 pages). The table of contents was rebuilt from the headings; in Word, right-click it and choose Update Field if the page numbers differ. |
| [`drop-tower-sop-rev1.0-preview.pdf`](drop-tower-sop-rev1.0-preview.pdf) | The same document rendered with LibreOffice, for a quick look. Word may break pages a little differently. |
| [`drop-tower-sop-rev1.0-release-edits-tracked.docx`](drop-tower-sop-rev1.0-release-edits-tracked.docx) | Not for release. The 2026-12-19 copy with all earlier changes accepted, and the 2026-12-20 release edits shown as tracked changes by "Claude", so each one can be checked. |
| [`preview-rev1.0-pages.png`](preview-rev1.0-pages.png) | Pages 1, 4 and 23 of the preview. |

The release edits are applied by [`tools/plan_final.py`](tools/plan_final.py)
(text edits, as tracked changes) and [`tools/finalize.py`](tools/finalize.py)
(accept everything, remove the comment parts, remove the gray placeholder
highlighting, drop the emptied "Past problem" column in section 10, number the
list paragraphs consistently, rebuild the table of contents, and update the
header, footer and document properties). [`tools/pages.py`](tools/pages.py)
reads the heading page numbers for the table of contents from the rendered PDF.

The sensor ratings in section 9.2 come from the manufacturers' data sheets:

- Dytran 3133A4, revision M (2021-06-25): 5000 g pk range, 7000 g pk shock,
  0.7 mV/g ±25 %
  ([archived copy](https://web.archive.org/web/20220327024630/https://www.dytran.com/images/product_pdf/3133A4_ds.pdf)).
  The 2012 revision A sheet describes an earlier 1 mV/g version with a 3000 g pk
  shock limit; the lab's unit (0.67 to 0.73 mV/g) matches the 0.7 mV/g version.
- PCB 350C04, revision D (2026-01-06): ±5,000 g pk range, ±50,000 g pk overload
  (shock), 1.0 mV/g ±30 %, the same in revisions A to C
  ([spec sheet](https://www.pcb.com/contentStore/docs/pcb_corporate/vibration/products/specsheets/350c04_d.pdf)).
  The team called the CH5 sensor the "10,000 g" accelerometer; the 9,442.9 G
  "Full Scale" in the TP4 is the recorder's 10 V input range divided by the
  sensitivity, not the sensor's rating.

## Revision 0.2 review draft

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

## Camera remote (Sony RM-VPR1)

[`camera-remote/`](camera-remote/README.md) has the specifications and
operating instructions of the Sony RM-VPR1, the wired remote used to start the
camera from outside the exclusion zone (SOP section 6.3), with notes on using it
with the RX100 IV at the drop tower. Added 2026-12-30.

## Accelerometer wire protector

[`wire-protector/`](wire-protector/README.md) has the CAD (STEP and STL), a
labeled rendering and the measured dimensions of the printed bracket that holds
an accelerometer cable on the drop tower. It was made after the CH5 cable broke
at its connector in October 2026; designed by Audrey Christiansen, modified by
Jinkwan Han, printed 2026-12-21 on the H2D. It is in SOP revision 1.1 (section
9.5 and Appendix H). Added 2026-12-31.

<img src="wire-protector/render.png" width="260" alt="Accelerometer wire protector (rendering of the CAD file)">
