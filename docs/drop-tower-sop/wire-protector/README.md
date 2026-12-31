# Accelerometer wire protector

A 3D-printed bracket that holds an accelerometer cable on the drop tower, so
that a pull on the cable is taken by the bracket instead of the sensor's
connector. It was made after the CH5 accelerometer (PCB 350C04) cable broke
at its connector: the signal was intermittent on 2026-10-17, the cable had
broken by 2026-10-19, and drop tower use was halted
([issue #115](https://github.com/vertical-cloud-lab/tensegrity-optimization/issues/115#issuecomment-6985797393)).

- Designed by Audrey Christiansen
  ([@achris0520](https://github.com/achris0520)) and modified by Jinkwan Han
  ([@ctrhjk](https://github.com/ctrhjk)).
- Printed on 2026-12-21 on the lab's Bambu Lab H2D.
- [`Wire_Protector.step`](Wire_Protector.step): the CAD, exported from Onshape
  on 2026-12-30 (the document's "Part Studio 1"). It was uploaded to the
  repository root on 2026-12-30 and moved here on 2026-12-31; the original
  upload is at commit
  [`94a508a`](https://github.com/vertical-cloud-lab/tensegrity-optimization/blob/94a508a32e5400a2979b8d880827fe26bf578554/Wire_Protector.step).
- [`wire-protector.stl`](wire-protector.stl): the same part as an STL,
  exported from the STEP with CadQuery (0.02 mm tolerance).
- [`render.py`](render.py) makes the STL and the renders below:
  `python render.py Wire_Protector.step <output-dir>` (CadQuery 2.8, numpy,
  Pillow, matplotlib).

![Wire protector, front and back, with the main features labeled](render-labeled.png)

*Rendering of `Wire_Protector.step`, made with [`render.py`](render.py).*

## Size and features

All values are measured from the STEP file. The model is drawn in inches, so
most dimensions are round numbers in inches.

| Item | Value |
| --- | --- |
| Overall size | 101.6 × 152.4 × 106.7 mm (4.0 × 6.0 × 4.2 in) |
| Volume of the solid | 215 cm³ (the printed mass depends on the infill) |
| Walls, floor and flange | 5.08 mm (0.2 in) thick |
| Front wall | 101.6 × 101.6 mm, with the drum, the pegs and one cable clip on it |
| Drum | 50.8 mm (2 in) diameter, standing 25.4 mm off the wall, with a flange at its end that has four tabs to keep the cable on |
| Pegs | 3, each 12.7 mm (1/2 in) in diameter and 25.4 mm long, with a wider head |
| Curved cable guides | one beside the upper left peg, and one that runs from the top edge of the front wall down toward the drum |
| Snap-in cable clips | 2, on the top edges of the two walls: a 3.0 mm round seat behind a 1.0 mm opening between two fingers 1.2 mm thick |
| Lugs | 2, on the side wall, each with a 6.35 mm (1/4 in) hole |
| Flange | 101.6 × 50.8 mm, at the top of the side wall, with two 10.4 mm (0.41 in) holes 76.2 mm (3 in) apart. The holes clear 3/8 in or M10 bolts |
| Floor | 50.8 × 96.5 mm, at the bottom of the front wall |

The clip fingers are about two extrusion lines wide with the 0.6 mm nozzle
used for this repository, so check each printed clip for cracks before use.

## Still to record

These are not in the CAD file or in issue #115, so they are not filled in
here or in the SOP:

- where the protector is bolted (which surface, and the bolt size), and a
  photo of it installed with a cable in it;
- the cable route through the clips, the drum and the pegs, and what the two
  lugs are for;
- the filament, infill and other print settings of the 2026-12-21 print.
