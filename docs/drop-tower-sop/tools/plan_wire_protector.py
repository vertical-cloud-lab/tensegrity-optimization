"""Revision 1.1 edits for the drop tower SOP (issue #115, 2026-12-31): add the
accelerometer wire protector (section 9.5, Appendices A and E, new Appendix H,
revision history, document control table and footer).

Runs on an unpacked copy of drop-tower-sop-rev1.0.docx. Every edit is written as
a tracked change by "Claude" dated 2026-12-31, so the result can be checked with
Accept / Reject in Word; build_rev1.1.sh then accepts them for the clean copy.

Usage: python plan_wire_protector.py <unpacked-dir> <tools-dir> <figure.jpg>
"""
import os
import sys

sys.path.insert(0, sys.argv[2])
from lxml import etree  # noqa: E402
from tc import WP, TrackDoc, find_body_p, ptext, w  # noqa: E402

xdir, figure = sys.argv[1], sys.argv[3]

# rev 1.0 has no comment or people parts; TrackDoc expects them, so give it empty
# stand-ins and remove them again after saving (they are not referenced anywhere)
STUBS = {
    "comments": '<w:comments xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>',
    "commentsExtended": '<w15:commentsEx xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml"/>',
    "commentsIds": '<w16cid:commentsIds xmlns:w16cid="http://schemas.microsoft.com/office/word/2016/wordml/cid"/>',
    "commentsExtensible": '<w16cex:commentsExtensible '
                          'xmlns:w16cex="http://schemas.microsoft.com/office/word/2018/wordml/cex"/>',
    "people": '<w15:people xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml"/>',
}
made = []
for name, xml in STUBS.items():
    path = f"{xdir}/word/{name}.xml"
    if not os.path.exists(path):
        open(path, "w").write('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + xml)
        made.append(path)

doc = TrackDoc(xdir, author="Claude", initials="CL", date="2026-12-31T00:30:00Z")
log = []


def P(needle, exact=False, nth=None):
    return find_body_p(doc, needle, nth=nth, exact=exact)


def body(spec, like):
    return dict(spec=spec, like=like)


# ---------------- document control table and footer ----------------
doc.replace(P("1.0, 2026-12-20", exact=True), "1.0, 2026-12-20", "1.1, 2026-12-31")
log.append("document control: revision 1.1, 2026-12-31")
foot = [p for p in doc.paragraphs(doc.trees["footer1"].getroot()) if "Revision 1.0, 2026-12-20" in ptext(p)]
assert len(foot) == 1, foot
doc.replace(foot[0], "Revision 1.0, 2026-12-20", "Revision 1.1, 2026-12-31")
log.append("footer: Revision 1.1, 2026-12-31")

# ---------------- 9.5 Accelerometer housing and cable strain relief ----------------
h95 = P("9.5 Accelerometer housing and cable strain relief", exact=True)
intro = h95.getnext()
assert ptext(intro).startswith("The accelerometers and the part of the cable"), ptext(intro)
doc.append_text(intro, " A second printed part, the wire protector (Appendix H), holds the cable itself. "
                       "It was made after the CH5 cable broke at its connector in October 2026.")
log.append("9.5 intro: wire protector sentence")

step3 = P("Fix the housing to the specimen or the base plate, and route the rest of the cable as in section 9.4.",
          exact=True)
doc.add_paragraphs_after(step3, [body(
    "Clip the accelerometer cable into the wire protector (Appendix H) and wind the slack onto its drum, so "
    "that the cable between the sensor and the protector is slightly slack and the connector carries no pull.",
    step3)])
log.append("9.5 procedure: step 4, wire protector")

ver = P("A light tug on the cable, away from the housing, does not move the sensor or load the connector.", exact=True)
doc.add_paragraphs_after(ver, [body(
    "The wire protector is fastened tight, has no cracks, and its clips still hold the cable.", ver)])
log.append("9.5 verification: wire protector bullet")

stop = P("The housing is cracked, the sensor moves in it, or the cable is not wrapped as shown.", exact=True)
doc.add_paragraphs_after(stop, [body(
    "The wire protector is loose or cracked, or a clip no longer holds the cable.", stop)])
log.append("9.5 stop: wire protector bullet")

# ---------------- Appendix A: requirement coverage ----------------
paras = doc.paragraphs()
slack = [p for p in paras if ptext(p).strip() == "Secure accelerometer slack"]
assert len(slack) == 1, len(slack)
cell = paras[paras.index(slack[0]) + 1]
assert ptext(cell).strip() == "9.4, 9.5", ptext(cell)
doc.append_text(cell, ", Appendix H")
log.append("Appendix A: secure accelerometer slack -> 9.4, 9.5, Appendix H")

# ---------------- Appendix E: the CH5 cable row ----------------
prev = P("Cable strain relief at both ends, slow-raise check, cable inspection, stop on missing impacts (9.4, 9.5).",
         exact=True)
doc.append_text(prev, " Wire protector added, first printed 2026-12-21 (9.5, Appendix H).")
log.append("Appendix E: CH5 row preventive step")

# ---------------- section 19: revision history row ----------------
r10 = P("First released version. All review changes accepted and comments removed; open blanks filled in",
        exact=False)
tr10 = doc.row_of(r10)
doc.insert_row_after(tr10, ["1.1", "2026-12-31",
                            "Accelerometer wire protector added: section 9.5, Appendices A and E, and the new "
                            "Appendix H.",
                            "J. Han; Claude Code", "Signatures above"])
log.append("section 19: revision 1.1 row")

# ---------------- Appendix H ----------------
hg = P("Appendix G. Safety key holder", exact=True)
g_body = hg.getnext()
cap_g = P("Figure G1. Safety key holder with both keys in it", exact=False)
img_g = cap_g.getprevious()
src_run = [r for r in img_g.iter(w("r")) if r.find(w("drawing")) is not None][0]

new = doc.add_paragraphs_after(cap_g, [
    dict(spec="Appendix H. Accelerometer wire protector", like=hg),
    body("The wire protector is a 3D-printed bracket that holds an accelerometer cable on the drop tower, so that "
         "a pull on the cable is taken by the bracket instead of the sensor's connector (section 9.5). It was made "
         "after the CH5 accelerometer cable broke at its connector in October 2026 (Appendix E). It was designed by "
         "Audrey Christiansen and modified by Jinkwan Han, and first printed on 2026-12-21 on the lab's Bambu Lab "
         "H2D.", g_body),
    body("Size: 101.6 × 152.4 × 106.7 mm (4.0 × 6.0 × 4.2 in). It has a 50.8 mm (2 in) drum to wind the cable "
         "slack on, three pegs with heads and two curved guides to route the cable, two snap-in clips with a 3 mm "
         "seat on the top edges of the walls, two lugs with 6.35 mm (1/4 in) holes, and a flange with two 10.4 mm "
         "holes 76.2 mm (3 in) apart, which clear 3/8 in or M10 bolts (Figure H1). The clip fingers are only about "
         "1.2 mm thick, so check them for cracks. CAD: Wire_Protector.step and an STL file in the project "
         "repository.", g_body),
])
log.append("Appendix H: heading and two paragraphs")

# figure: full text width
sect = doc.body.find(w("sectPr"))
pg, mar = sect.find(w("pgSz")), sect.find(w("pgMar"))
text_w_twips = int(pg.get(w("w"))) - int(mar.get(w("left"))) - int(mar.get(w("right")))
from PIL import Image  # noqa: E402

iw, ih = Image.open(figure).size
cx = text_w_twips * 635
cy = int(cx * ih / iw)
rid = doc.add_image(figure, "image12.jpg")
run = doc.drawing_run_like(src_run, rid=rid, cx=cx, cy=cy)
for dp in run.iter("{%s}docPr" % WP):
    dp.set("name", "Figure H1")
    dp.set("descr", "Rendering of the accelerometer wire protector from the front and from the back and underside, "
                    "with the drum, pegs, cable guides, snap-in clips, lugs and flange labeled.")
img_p = doc.new_paragraph(None, like=img_g)
ins = doc.make_ins()
ins.append(run)
img_p.append(ins)
new[-1].addnext(img_p)
doc.add_paragraphs_after(img_p, [dict(
    spec="Figure H1. Wire protector: (a) front and (b) back and underside, with the main features labeled "
         "(rendering of the CAD file). Rendering: Claude, 2026-12-31.", like=cap_g)])
log.append("Appendix H: Figure H1 and caption")

doc.save()
for path in made:
    os.remove(path)
print("\n".join(log))
print("edits:", len(log))
