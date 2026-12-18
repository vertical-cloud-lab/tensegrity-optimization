"""Safety key holder for the drop tower's two safety keys (Klein 601-6 / 601-10
screwdrivers, 3/16 in round shank, tips cut off). Wall or bench-edge rack: the
keys hang shank-down through two holes, handles resting on the shelf.
Units: mm. Usage: python keyholder.py <outdir>"""
import sys
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else "."

W = 120.0          # width
BACK_T = 5.0       # back plate thickness
BACK_H = 70.0      # back plate height (top of shelf to bottom of plate)
SHELF_T = 14.0     # shelf thickness
SHELF_D = 45.0     # shelf depth in front of the back plate
HOLE_D = 6.0       # shank 3/16 in = 4.76 mm, plus clearance (prints slightly undersize)
HOLE_SPACING = 60.0  # handles are about 30 mm across; leaves room to grab each one
HOLE_Y = 25.0      # hole centre from the front face of the back plate
CHAMFER = 2.0      # lead-in at the top of each hole
GUSSET_T = 5.0
SCREW_D = 4.5      # #8 or M4 wood screw
SCREW_HEAD_D = 9.0
SCREW_SPACING = 90.0
SCREW_Z = -45.0    # below the shelf top

# back plate: x across, y out from the wall, z up; top of the shelf at z = 0
back = cq.Workplane("XY").box(W, BACK_T, BACK_H, centered=(True, False, False)).translate((0, 0, -BACK_H))
shelf = (cq.Workplane("XY").box(W, SHELF_D, SHELF_T, centered=(True, False, False))
         .translate((0, BACK_T, -SHELF_T)))
body = back.union(shelf)

# gussets under the shelf at both ends
for x in (-W / 2 + GUSSET_T / 2, W / 2 - GUSSET_T / 2):
    g = (cq.Workplane("YZ").polyline([(BACK_T, -SHELF_T), (BACK_T + SHELF_D - 5, -SHELF_T),
                                       (BACK_T, -BACK_H + 8)]).close()
         .extrude(GUSSET_T / 2, both=True).translate((x, 0, 0)))
    body = body.union(g)

# key holes, with a chamfered lead-in at the top
for x in (-HOLE_SPACING / 2, HOLE_SPACING / 2):
    body = body.cut(cq.Workplane("XY").circle(HOLE_D / 2).extrude(SHELF_T + 2)
                    .translate((x, BACK_T + HOLE_Y, -SHELF_T - 1)))
body = body.edges(cq.selectors.BoxSelector((-W, BACK_T, -0.1), (W, BACK_T + SHELF_D, 0.1))) \
    .edges("%CIRCLE").chamfer(CHAMFER)

# countersunk screw holes through the back plate
for x in (-SCREW_SPACING / 2, SCREW_SPACING / 2):
    hole = cq.Workplane("XZ").center(x, SCREW_Z).circle(SCREW_D / 2).extrude(-BACK_T - 1).translate((0, -0.5, 0))
    csk = (cq.Workplane("XZ").workplane(offset=-BACK_T).center(x, SCREW_Z).circle(SCREW_HEAD_D / 2)
           .workplane(offset=(SCREW_HEAD_D - SCREW_D) / 2).circle(SCREW_D / 2).loft())
    body = body.cut(hole).cut(csk)

# labels: "SAFETY KEYS" on the front edge of the shelf, "1" and "2" beside the holes
try:
    front = (cq.Workplane("XZ").workplane(offset=-(BACK_T + SHELF_D))
             .center(0, -SHELF_T / 2).text("SAFETY KEYS", 7.0, -0.8, halign="center", valign="center"))
    body = body.cut(front)
    for i, x in enumerate((-HOLE_SPACING / 2, HOLE_SPACING / 2), start=1):
        lbl = (cq.Workplane("XY").center(x + 14, BACK_T + HOLE_Y)
               .text(str(i), 8.0, -0.8, halign="center", valign="center"))
        body = body.cut(lbl)
    labels = True
except Exception as e:  # no usable font on this machine
    print("labels skipped:", e)
    labels = False

bb = body.val().BoundingBox()
print("size mm: %.1f x %.1f x %.1f" % (bb.xlen, bb.ylen, bb.zlen), "volume cm3: %.1f" % (body.val().Volume() / 1000),
      "labels:", labels)
cq.exporters.export(body, f"{OUT}/safety-key-holder.step")
cq.exporters.export(body, f"{OUT}/safety-key-holder.stl", tolerance=0.05, angularTolerance=0.1)
