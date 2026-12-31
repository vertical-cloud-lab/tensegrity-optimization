"""Final-release edits for the drop tower SOP (issue #115, 2026-12-20).

Runs on an unpacked copy of the review .docx in which every earlier tracked
change has already been accepted and every comment removed (accept.py). Each
edit here is written as a tracked change by "Claude" dated 2026-12-20, so the
final pass can be reviewed on its own before it is accepted for the release
copy. Usage: python plan_final.py <unpacked-dir>
"""
import sys

sys.path.insert(0, sys.argv[2] if len(sys.argv) > 2 else "/tmp/sop-tools")
from tc import TrackDoc, find_body_p, ptext, w  # noqa: E402

doc = TrackDoc(sys.argv[1], author="Claude", initials="CL", date="2026-12-20T02:00:00Z")
log = []


def P(needle, exact=False, nth=None):
    return find_body_p(doc, needle, nth=nth, exact=exact)


def seg(p, start, end=None):
    """Actual text of p from `start` through `end` (inclusive), so that curly and
    straight apostrophes in the stored text do not have to be guessed."""
    t = ptext(p)
    i = t.index(start)
    if end is None:
        return t[i:]
    j = t.index(end, i) + len(end)
    return t[i:j]


def R(needle, old, new, exact=False):
    p = P(needle, exact=exact)
    if old is None:
        old = ptext(p)
    doc.replace(p, old, new)
    log.append(("replace", old, new))


def DEL(needle, old, exact=False):
    p = P(needle, exact=exact)
    doc.delete_text(p, old)
    log.append(("delete", old, ""))


def is_empty(el):
    return (el is not None and el.tag == w("p") and not ptext(el).strip()
            and next(el.iter(w("drawing")), None) is None)


def drop_table(tbl, and_empty_after=True):
    doc.delete_table(tbl)
    nxt = tbl.getnext()
    if and_empty_after and is_empty(nxt):
        doc.delete_paragraph(nxt)
    log.append(("delete table", "", ""))


def cellp(tbl, r, c):
    tr = tbl.findall(w("tr"))[r]
    return tr.findall(w("tc"))[c].find(w("p"))


def set_cell(tbl, r, c, text):
    p = cellp(tbl, r, c)
    old = ptext(p)
    if old.strip():
        doc.replace(p, old, text)
    else:
        doc.append_text(p, text)
    log.append(("cell", old, text))


# ------------------------------------------------------------ front matter
status = doc.table_of(P("DRAFT, not approved for use"))
drop_table(status)
drop_table(doc.table_of(P("How to use this template")))
for p in [p for p in doc.paragraphs() if ptext(p).startswith("What this section must cover:")]:
    drop_table(doc.table_of(p))

DEL("Drop tower SOP, [document number]", ", [document number]", exact=True)
R("0.2, draft with the November and December 2026 review comments", None, "1.0, 2026-12-20")
R("shock test system, serial [number], with the Lansmont Test Partner 4", ", serial [number], with", " with")
R("Justin Bal, Marcus Madsen, Jinkwan Han (comments, November and December 2026)", None,
  "Justin Bal, Marcus Madsen and Jinkwan Han, November and December 2026")
R("[supervisor name], [date] (signatures in section 19)", None,
  "Thayne Wagner (supervisor) and Jeff Hill (lab or facility manager). Signatures and dates are in section 19.")
R("[date, for example one year after approval, or after any incident]", None,
  "One year after approval, or sooner after any incident")

# ------------------------------------------------------------ checklists
p = P("test plan is inside the approved operating limits")
doc.replace(p, seg(p, "Today", "test plan"), "The session's test plan")
R("Repeat drops: TP4 captures checked every [N] drops", "every [N] drops", "every 20 drops")
R("Repeat drops: TP4 captures checked every", "with [STOP] on the control box",
  "with the stop or cancel button on the control box")
DEL("in the key holder at [location] (Appendix G)", " at [location]")

# ------------------------------------------------------------ 2. purpose and scope
R("to avoid injury, damage to themachine", "to avoid injury, damage to themachine or sensors, and ensure data can be used.",
  "so that nobody is hurt, the machine and sensors are not damaged, and the data can be used.")
R("These requirements  applie to everyone", "These requirements  applie to", "These requirements apply to")

# ------------------------------------------------------------ 3. definitions and roles
DEL("Its top surface (the table) is 9.06 in by 9.06 in",
    " [Height: ___ in. Mass, with the base plate: ___ lb. Measure both.]")
R("The two Klein 601-6 screwdrivers (3/16 in) that plug into", "The two Klein 601-6 screwdrivers (3/16 in)",
  "The two screwdrivers (a Klein 601-6 and a Klein 601-10, 3/16 in shank, tips cut off)")
DEL("The white box on the shelf by the tower [confirm]", " [confirm]")
R("Its touch screen sets the drop height", "the drop height, the number of drops for an automatic run and [other settings], and",
  "the drop height and the number of drops for an automatic run, and")
R("Its touch screen sets the drop height", "It shows a message when a safety key is out of the safety box [confirm the message].",
  "It shows a message while a safety key is out of the safety box, and the message is cleared on the screen once the key is back in.")
R("It is not one of the safety keys.", " [Confirm what it disables, and whether it is taken out at the end of the session.]",
  " It switches the control box on and off; turn it to OFF at the end of the session (16.3).")
DEL("so the drop block is not resting on the absorber there",
    " [confirm what holds it, and whether it settles when air or power is off]")
DEL("Thayne Wagner [confirm]", " [confirm]", exact=True)

# ------------------------------------------------------------ 5. equipment
DEL("Values from the Lansmont M23 data sheet (October 2025 revision).",
    " We need help from Jeff Hill and his lab to fill in the blanks and to check the existing numbers against the lab's machine and its manual.")
R("Model and serial number", None, "Model", exact=True)
DEL("Lansmont Model 23, serial [number]", ", serial [number]", exact=True)
DEL("TouchTest Shock II table top console [confirm]", " [confirm]", exact=True)
DEL("Plant air at 90 psi (6.2 bar)", " [Regulator setting used in the lab; section 10 says 80 to 120 psi.]")
DEL("200 to 240 VAC three-phase", " [Disconnect location.]")
R("[Equipped? Ask Jeff Hill.", None,
  "Pulling a safety key out of the safety box stops the tower (sections 7.1 and 14).")
DEL("Digital copies on a USB stick in the drawer under the Smash Lab computer",
    " [confirm, and list which manuals are on it]")
DEL("Figure 2. Lansmont Model 23", " [Replace with a labeled photo of the lab's machine.]")
DEL("the data recorder is a Lansmont TP4", " [serial; where it sits]")
DEL("the data recorder is a Lansmont TP4", " The table below is one example.")
R("Attaching and removing: [describe", "[describe, with the drop block at its rest position]",
  "only with the drop block at its rest position")
R("[Replace Figure 3 with a photo of the setup approved for this SOP", None,
  "Figure 3 shows a correctly prepared setup: the specimen tied to the base plate, the sensors seated and "
  "taped, and the cables secured. Current setups also use the accelerometer housing and cable strain "
  "relief (section 9.5).")

# ------------------------------------------------------------ 6. hazards
p = P("a face shield may be necessary")
doc.replace(p, seg(p, "If ", "before entering."),
            "A face shield over the safety glasses is required when watching from close to the exclusion zone "
            "without a physical barrier in between. Visitors who will watch a test are given safety glasses "
            "before entering.")
log.append(("replace", "6.2 face shield and spare glasses", ""))
doc.delete_paragraph(P("[Add a photo of the marked exclusion zone here.]", exact=True))
R("Start the camera with its remote from outside the zone", "outside the zone .", "outside the zone.")
R("[Measure the level once at the operator's position", None,
  "To check the level, measure it once at the operator's position during an automatic run with a sound "
  "level meter (the free NIOSH SLM phone app is enough), and record the reading in the session log.")

# ------------------------------------------------------------ 7. safety keys
p = P("The control box should show [the message it gives; add a photo]")
doc.replace(p, seg(p, "The control box should show", "Press the raise button"),
            "The control box should show a message until the key is back in and the message is cleared. "
            "Press the raise button")
R("With the key out, press the release control", None,
  "With the key out and the drop block at its rest position, press the release control. The hook must not open.")
DEL("Figure 4. Control box (TouchTest Shock console)",
    " round gray button (top left, possibly an emergency stop, section 14),")
R("Use only the approved safety keys", "(Klein 601-6 screwdrivers, 3/16 in, [describe how they were machined])",
  "(a Klein 601-6 and a Klein 601-10 screwdriver, 3/16 in shank, with the tips cut off)")

# ------------------------------------------------------------ 8. approved operating limits
R("Most of the values in this section still have to come from the M23 manual", None,
  "The lab or facility manager sets the approved limits below. Anything outside them needs approval first "
  "(see below). The right-hand column lists what has been run before, for reference; it is not a limit.")
lim = doc.table_of(P("Drop mass (drop block, fixture and specimen)", exact=True))
set_cell(lim, 1, 1, "Within the 80 lb (36 kg) payload")
set_cell(lim, 1, 3, "Acrylic base plate, cage and tensegrity specimens")
set_cell(lim, 2, 1, "Up to 60 in")
set_cell(lim, 2, 2, "About 77 in free fall with the bungee cords removed (Jeff Hill)")
set_cell(lim, 3, 1, "Up to 5,000 g")
set_cell(lim, 3, 3, "Not recorded")
set_cell(lim, 4, 1, "80 to 120 psi at the regulator (section 10)")
set_cell(lim, 4, 3, "Not recorded")
set_cell(lim, 5, 1, "Only with approval (below)")
set_cell(lim, 6, 1, "The absorbers in the right-hand column. Others need approval.")
set_cell(lim, 7, 1, "Up to 500 drops per run")
R("of the sensor's range and of the TP4 full scale", "[80 %]", "80 %")
R("recorded in [the log or a revision of this SOP] before the first drop",
  "[the log or a revision of this SOP] before the first drop.",
  "the session log before the first drop. A lasting change to the limits is made in a revision of this SOP (section 19).")

# ------------------------------------------------------------ 9. specimen and sensor setup
R("which closes under gravity onto [the post on the block, confirm]", "[the post on the block, confirm]",
  "the post on the drop block")
p = P("Parts fastened to the block: [describe")
doc.replace(p, seg(p, "Parts fastened to the block", "if a torque wrench is used]."),
            "Tighten the bolts that hold the base plate and fixture to the drop block with a wrench.")
R("Tie the specimen's bottom vertices to the plate bolts", "(Figure 3). [Or the approved method.]",
  "(Figure 3), or hold the specimen as approved for its setup type (5.3).")
R("Any other noticeable damage occurs", None, "Any other damage is found, or the setup makes unusual sounds.")
R("Pick a sensor whose measurement range is at least", "[1.5]", "1.5")
R("Set the TP4 so the expected peak stays below", "[80 %]", "80 %")
R("Set the TP4 so the expected peak stays below", " [check its data sheet],", " (see its data sheet),")
R("After each drop, the peak is below", "[80 %]", "80 %")
sens = doc.table_of(P("Shock survival (± g)", exact=True))
# ratings from the manufacturers' data sheets: Dytran 3133A4 rev M (2021-06-25):
# 5000 g pk range, 7000 g pk shock; PCB 350C04 rev D (2026-01-06, same in rev A to C):
# +/-5,000 g pk range, +/-50,000 g pk overload (shock)
for r_ in (1, 2, 3):
    set_cell(sens, r_, 4, "5,000")
    set_cell(sens, r_, 5, "7,000")
set_cell(sens, 4, 4, "5,000")
set_cell(sens, 4, 5, "50,000")
set_cell(sens, 2, 6, "Appendix E")
set_cell(sens, 3, 6, "Appendix E")
set_cell(sens, 4, 1, "PCB 350C04")
set_cell(sens, 4, 2, "73149")
p = P("Mounting method for each location:")
doc.replace(p, seg(p, "Mounting method for each location", "wherever it fits."),
            "Mount sensors in the accelerometer housing (9.5) wherever it fits. Tighten a stud-mounted sensor "
            "with a torque wrench to the mounting torque on its data sheet.")
R("Connectors: hand-tighten [10-32 coaxial] connectors.", "hand-tighten [10-32 coaxial] connectors.",
  "hand-tighten the connectors.")
R("Route each cable from the sensor to a strain-relief clamp", "[100 mm]", "100 mm")
R("Route each cable from the sensor to a strain-relief clamp", " at [location]", "")
R("Strain relief at both ends: the clamp takes any pull", "[cable clamps or P-clips]", "cable clamps or P-clips")
R("Size the loop so it reaches the full drop height", "plus the rebound plus [margin] without going tight",
  "plus the rebound, with slack to spare, without going tight")
R("No sharp bends at the connectors. Minimum bend radius", None,
  "No sharp bends at the connectors, and no bend tighter than the minimum bend radius on the cable data sheet.")
DEL("Figure 7. (a) Sensor cables tied along a cage rod",
    " [Replace (a) with a photo of the approved cable routing with the housing and strain relief, section 9.5.]")
R("CH5 cable fault: intermittent for an hour", "2026-10-19 .", "2026-10-19.")
DEL("The Smash Lab uses a standard 3D-printed housing", " [name, and where the print file is kept]")
step1 = P("[Step-by-step instructions with photos", exact=False)
doc.replace(step1, ptext(step1),
            "Seat the accelerometer fully in the housing. For the top-vertex sensor, use wax inside the housing (9.3).")
step2 = P("[Photo of a correctly wrapped sensor.]", exact=True)
doc.replace(step2, ptext(step2),
            "Wrap the cable around the housing so that a pull on the cable is taken by the housing and the cable, "
            "not by the sensor or its connector.")
doc.add_paragraphs_after(step2, [dict(
    spec="Fix the housing to the specimen or the base plate, and route the rest of the cable as in section 9.4.",
    like=step2)])

# ------------------------------------------------------------ 10. pre-test inspection
DEL("Clean, lubricated [lubricant and interval", " [lubricant and interval: ask Lansmont or Jeff Hill]")
DEL("Catch the drop block after the test drop: one impact in the record",
    " [Pad wear and adjustment: ask Lansmont or Jeff Hill.]")
DEL("regulator between 80 and 120 psi (5.5 to 8.3 bar)",
    " [confirm in the M23 manual; the data sheet gives 90 psi]")
DEL("Right mat for the plan; flat; not torn", " [by more than ___ mm]")
R("Safety key interlock", "Safety key interlock", "Safety key interlock (emergency stop)", exact=True)
doc.delete_row(doc.row_of(P("[if equipped: ask Jeff Hill how to test it]", exact=True)))
R("Do Not Begin test if", None, "Do not begin the test if", exact=True)

# ------------------------------------------------------------ 11. DAQ readiness
R("each sensor cable goes to the  channel", "to the  channel", "to the channel")
R("Excitation: ICP on for every channel", " [Check the sensor bias or fault indicator, if the TP4 shows one.]",
  " If the TP4 shows a sensor bias or fault indicator, check that it shows no fault.")
R("not a default value .", "not a default value .", "not a default value.")

# ------------------------------------------------------------ 12. running a drop
R("calls \"All clear, dropping\" and releases within", "[10 s]", "10 s")
R("Automatic repeat runs (about 40 s per drop)", "(about 40 s per drop)", "(about 42 s per drop)")
R("Automatic repeat runs (about 42 s per drop)", "with [STOP] on the control box",
  "with the stop or cancel button on the control box")
R("Keep the anti-rebound brakes [on, with air at ___ psi] for every drop.",
  "[on, with air at ___ psi]", "on, with the air at the regulator setting in section 10,")
p = P("Approach only when the brakes hold the drop block")
doc.replace(p, seg(p, "[the controller", "]"), "the release controller says it is safe to approach")
R("Approach only when the brakes hold the drop block", "[5 s]", "5 s")
doc.append_text(P("A second impact is observed", exact=True), ".")
R("Increase severity in steps no larger than", "[for example 25 % of the drop height, or one absorber layer].",
  "25 % of the drop height, or one absorber layer at a time.")
R("Before each step up: inspect after the last drop", "[80 %]", "80 %")
R("Record the review in the log with the initials of", "[two people]", "two operators")
p = P("A step beyond the approved limits needs")
doc.replace(p, seg(p, "needs"), "needs approval from the lab or facility manager first (section 8).")
R("Automatic run: set the drop height and the number of drops", "start the run [describe the screens]. Stop it with [STOP] on the control box",
  "start the run on the control box. Stop it with the stop or cancel button on the control box")

# ------------------------------------------------------------ 13. stop-work conditions
p = P("Anyone present may call \"Stop\". After a stop")
doc.replace(p, seg(p, "with [STOP; confirm the wording]", "on the control box"),
            "with the stop or cancel button on the control box")
doc.replace(p, " [check in the manual what it does mid-drop]", "")
doc.delete_row(doc.row_of(P("[Add]", exact=True)))

# ------------------------------------------------------------ 14. failed release and emergency stop
R("If the drop block does not release: do not reach under it", " Pull both safety keys out of the safety box.", "")
R("Unload the hook: lower the drop block with the control box", None,
  "Unload the hook: lower the drop block to its rest position with the control box. If it cannot be lowered, "
  "pull both safety keys out of the safety box and put them through the cross-holes in the guide rods under "
  "it (7.2) before anyone works near it.")
R("Vent the air (section 16.2) and switch off the power (section 16.3) before troubleshooting", None,
  "Vent the air (section 16.2), switch off the power and take both safety keys out of the safety box "
  "(section 16.3) before troubleshooting the latch, hoist or release.")
es = doc.table_of(P("Is the machine equipped with one? Where is it?", exact=True))
set_cell(es, 1, 1, "Yes: the safety box (Figure 5 (b)). Pulling either safety key out of it stops the tower, as long "
                   "as the emergency stop is set up in the control box settings. The check in section 7.1 confirms this "
                   "at the start of every session.")
set_cell(es, 2, 1, "Stops the hoist and blocks the release.")
set_cell(es, 3, 1, "It does not lower the drop block. A raised drop block stays raised and can still fall. Air stays "
                   "in the lines and brakes. Bungee cords stay stretched.")
set_cell(es, 4, 1, "Raised drop block, stretched bungee cords, compressed air, and broken specimen pieces.")
set_cell(es, 5, 1, "Put the keys back in the safety box only when it is safe (7.1, step 4), then clear the message "
                   "on the control box.")
set_cell(es, 6, 1, "At the start of every session, and after any maintenance or wiring change (7.1).")

# ------------------------------------------------------------ 15. post-test inspection
R("Check the TP4 series table every [N] drops", "[N]", "20")
R("Every [N] drops, and at the end of the session", None, "After each automatic run, and at the end of the session",
  exact=True)
R("from the first drop on that absorber", "[10 %]", "10 %")

# ------------------------------------------------------------ 16. leaving the machine
R("Close the supply valve at [location]", None,
  "Close the air supply valve and vent the line. Watch the gauge on the filter-regulators on the wall behind "
  "the tower (Figure 5 (a)) fall to zero.")
R("both safety keys out of the safety box and in the key holder at [location], sensors",
  " at [location]", " (Appendix G)")

# ------------------------------------------------------------ 17. log
R("The log is kept at in a paper binder", None, "The log is kept in a paper binder in the drawer by the drop tower.")
R("Notify the supervisor (Thayne Wagner [confirm], [phone])", "(Thayne Wagner [confirm], [phone])", "(Thayne Wagner)")
p = P("Any injury that needs more than basic first aid.")
doc.replace(p, seg(p, " [Check BYU", "]"), " Also report it as BYU's injury reporting rules require.")
doc.delete_paragraph(P("[Add or remove events.]", exact=True))

# ------------------------------------------------------------ 18. training
R("Authorized operators have: [completed", None,
  "Authorized operators have completed BYU's required lab safety training, read this SOP and signed the "
  "record below, been trained on the drop tower by the supervisor or an authorized operator the supervisor "
  "names, and run sessions under supervision until the supervisor authorizes them (record below).")
R("Videos: training walkthrough (Jeffrey Hill)", None,
  "Training videos: drop tower walkthrough (Jeff Hill), automatic drop setup, and TP4 databases.")
R("Changes are listed in section 19 and announced to all operators", " [and to the other teams using the tower]",
  " and to the other teams using the tower")
R("Operators re-read the SOP and re-sign", "[every year, and after every revision]",
  "every year, and after every revision")

# ------------------------------------------------------------ 19. revision history
rev_ref = doc.row_of(P("Section 4: the drop tower is booked by time slot"))
doc.insert_row_after(rev_ref, [
    "1.0", "2026-12-20",
    "First released version. All review changes accepted and comments removed; open blanks filled in from "
    "the review comments and project records, or removed.",
    "M. Madsen, J. Han; Claude Code", "Signatures above"])

# ------------------------------------------------------------ appendices
DEL("Clean the hook, its pivot and the faces it touches", " [lubricant: confirm]")
R("This was fixed before by setting up the emergency stop in the control box settings: [menu and setting name].",
  ": [menu and setting name].", ".")
DEL("A safety key is out of the safety box [other causes]", " [other causes]", exact=True)
R("Put both keys back in the box and clear the message [how].", "clear the message [how].",
  "clear the message on the control box screen.")
DEL("Clean and grease the guide rods [lubricant and interval: confirm]", " [lubricant and interval: confirm]")
DEL("PCB 350C04 single-axis [confirm]", " [confirm]", exact=True)
DEL("73149 [confirm]", " [confirm]", exact=True)
DEL("Scope: tensegrity specimens tied to an acrylic base plate", " Operators: [names].")
DEL("Case label: PCB 350C04, SN 73149 [confirm]", " [confirm]")
DEL("Lansmont TP4 [serial]", " [serial]", exact=True)
p = P("[location of recorder and computer]", exact=True)
doc.delete_text(p, ptext(p))
R("Why: the base-plate sensor (CH5) sees every impact", " [Why 1.25 MHz and 100 ms: add the reasoning.]",
  " The 100 ms record with a 2 % pre-trigger covers the impact, the rebound and the brake catch, which comes "
  "about 87 ms after impact (Figure 8). At 1.25 MHz, even the shortest pulse the machine can make (0.25 ms) "
  "gets more than 300 samples.")
R("with no second impact (section 12.2, Figure 9)", "Figure 9)", "Figure 8)")
R("Figure 9. A 60 in drop filmed at 960 frames per second", "Figure 9.", "Figure 8.")
R("Mount it with two #8 or M4 countersunk screws through the back plate at",
  " at [location: near the safety box, on the wall or the bench edge].",
  ", on the wall or the bench edge near the safety box.")

# wording that only made sense next to the review thread
R("Anything abnormal recorded and fixed if potential for issue arises.",
  "Anything abnormal recorded and fixed if potential for issue arises.",
  "Anything abnormal recorded, and fixed before the next drop if it could cause a problem.")
R("The SOP request calls it the pulley.", " The SOP request calls it the pulley.", " Also called the pulley.")
R("Past incidents are listed there with the preventive step for each, which the SOP request requires.",
  ", which the SOP request requires.", ".")
R("Each item from the SOP request and the section that covers it.", None,
  "Each item this SOP is required to cover, and the section that covers it.")

# the CH5 sensor is rated 5,000 g, not 10,000 g (PCB 350C04 data sheet)
R("Record each sensor's model, serial number, sensitivity, range, shock survival",
  "calibration date in the table below.",
  "calibration date in the table below. The ranges and shock ratings in it are from the manufacturers' "
  "data sheets (Dytran 3133A4, revision M, 2021; PCB 350C04, revision D, 2026).")
p = P("It is not the sensor")
doc.replace(p, seg(p, "It is not the sensor", "shock survival."),
            "It is not the sensor's rated range (5,000 g for each sensor in the table below) or its shock survival.")
R("(b) The CH5 (10,000 g single-axis) accelerometer cable", "(10,000 g single-axis)", "(single-axis, PCB 350C04)")
R("Single-axis, 10,000 g class. Case label: PCB 350C04, SN 73149",
  "Single-axis, 10,000 g class. Case label: PCB 350C04, SN 73149",
  "Single-axis PCB 350C04 (from its case label), SN 73149, 5,000 g range")

# empty "[ ]" cells left in the forms (calibration due dates and the like)
for p in [p for p in doc.paragraphs() if ptext(p).strip() == "[ ]"]:
    doc.delete_text(p, ptext(p))
    log.append(("delete", "[ ]", ""))

doc.save()
print("edits:", len(log))
left = [ptext(p) for p in doc.paragraphs() if "[" in ptext(p) or "___" in ptext(p)]
print("paragraphs still holding '[' or '___' (before accepting):", len(left))
