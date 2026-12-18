"""Apply Claude's review of the drop tower SOP draft as tracked changes and
threaded comment replies. Usage: python plan.py <unpacked-docx-dir>"""
import copy
import sys

sys.path.insert(0, "/tmp/sop-tools")
from lxml import etree  # noqa: E402

from tc import TrackDoc, w, ptext, visible_runs, W14, WP  # noqa: E402
import research as RS  # noqa: E402

d = TrackDoc(sys.argv[1], author="Claude", initials="CL", date="2026-12-18T21:00:00Z")
P = d.P
_R_LOG = []


def R(p_, old_, new_, nth_=0):
    _R_LOG.append(new_)
    return d.replace(p_, old_, new_, nth_)


def rep(needle, old, new, nth=0, pn=None):
    p = P(needle, nth=pn)
    return R(p, old, new, nth)


def row(needle, pn=None):
    return d.row_of(P(needle, nth=pn))


def cell_p(tr, ci):
    return tr.findall(w("tc"))[ci].find(w("p"))


LISTNUM = lambda like: dict(like=like)  # noqa: E731

# --------------------------------------------------------------------------
# Front matter
# --------------------------------------------------------------------------
st = P("Status, 2026-10-29: DRAFT TEMPLATE")
R(st, "Status, 2026-10-29: DRAFT TEMPLATE, not approved for use.",
  "Status, 2026-12-18: DRAFT, not approved for use.")
R(st, " (issue #115; section 17.3)", " (Appendix E)")
d.append_text(st, " [Update: is drop tower use still halted?]")

rep("0.1, template generated 2026-10-29", "0.1, template generated 2026-10-29 from the project repository",
    "0.2, draft with the November and December 2026 review comments, 2026-12-18")
rep("Lansmont Test Partner 4 (TP4) data recorder (PR #28", " (PR #28, issue #27)", "")
rv = P("[name, role, date]")
R(rv, "[name, role, date]", "Justin Bal, Marcus Madsen, Jinkwan Han (comments, November and December 2026); "
  "Claude (suggested changes, 2026-12-18)")
rep("Everything else was drafted from the project's repository records",
    "the project's repository records (linked under Sources in each section)",
    "the project's test records")

# --------------------------------------------------------------------------
# 1.1 Start of session
# --------------------------------------------------------------------------
p = P("At least two authorized operators are present.")
R(p, "At least two authorized operators are present. One is named release controller and recorded in the log.",
  "Two authorized operators are present for setup, setup changes and the test drop: a release controller and "
  "a spotter, both named in the log. One authorized operator may run repeat drops and automatic runs alone (12.4).")
R(cell_p(d.row_of(p), 2), "12.1, 18", "12.1, 12.4, 18")
d.reply(2, "Changed to two people for setup, setup changes and the test drop, and one person for repeat drops and "
        "automatic runs, as you described in your comments on 1.2. The one person still has to stay in the room and "
        "watch the tower for the whole run (12.4, 16.1).")

p = P("Everyone in the room is wearing eye protection IF there is a")
R(p, "IF there is a", "if there is a")
R(p, "possibility of fragmentation.", "fragmentation risk.")
R(cell_p(d.row_of(p), 2), "6.2", "6.2, 6.5")
d.reply(4, "Done. Fragmentation risk is now defined in a new section 6.5 (brittle materials, parts stacked or "
        "pinched between rigid surfaces, prestressed specimens such as tensegrity structures, and the test drop of a "
        "new setup). The right-hand column now points to 6.2 and 6.5. The technical term for the hazard is a "
        "projectile or flying-particle hazard; \"fragmentation\" is fine for the SOP.")

p = P("Safety keys are out of the safety box")
R(p, "Safety keys are out of the safety box . Key interlock check done and recorded.",
  "Drop block lowered to its rest position before setup starts. Interlock check done and recorded: with a "
  "safety key out of the safety box, the tower does not raise or release.")
d.reply(5, "Changed as you suggested: the start-of-session item is now that the drop block is at its rest position "
        "before setup starts, and 7.1 now says to pull the safety keys only before reaching under the drop block, "
        "for maintenance and troubleshooting, and in an emergency. One flag: the SOP request says \"Require removal "
        "of the safety key before working on the machine\", so whoever wrote the requirements (Dr. Hill?) should "
        "agree to this. To cover the gap I added a rule in 7.1 that nobody touches the control box while anyone's "
        "hands are on the drop block.")

p = P("Accelerometers suit the expected peak, are mounted")
R(p, "with strain relief. ", "with the strain relief device (9.5). ")
R(p, "(i.e. manually raise the block)", "(raise it slowly with the control box and watch the cables)")
R(cell_p(d.row_of(p), 2), "9.2 to 9.4", "9.2 to 9.5")
d.reply(6, "Added section 9.5, \"Accelerometer housing and cable strain relief\", with placeholders for your photos "
        "and steps, and pointed this item and the 1.2 item to it.")

p = P("Exclusion zone marked and clear.")
R(p, " [Guard or shield] in place.", "")
d.reply(9, "Removed the guard placeholder (Justin's 6.3 edits drop the guard) and added a placeholder for the "
        "photo of the marked zone in 6.3, item 1.")

p = P("est log opened for the session.")
R(p, "TP4 test log opened for the session.", "TP4 session and the paper session log (Appendix B) opened.")
R(cell_p(d.row_of(p), 2), "17", "11, 17")

# --------------------------------------------------------------------------
# 1.2 Before the test drop
# --------------------------------------------------------------------------
h = P("1.2 Before every drop")
R(h, "Before every drop", "Before the test drop (the first drop after any change to the setup)")
d.reply(13, "Done: 1.2 is now the checklist for the test drop, the first drop after any change to the specimen or "
        "setup, with two people present. 1.3 covers the checks after the test drop, plus the shorter checks for "
        "repeat drops and automatic runs with one person present. The full procedure is a new section 12.4, and "
        "\"test drop\" and \"spotter\" are defined in section 3.")

p = P("Accelerometers attached using correct housing unit")
R(cell_p(d.row_of(p), 2), "9.3, 9.4", "9.3 to 9.5")
d.reply(20, "Added section 9.5 for the accelerometer housing, with placeholders for your photos and steps.")

p = P("Nobody inside the exclusion zone. Everyone wearing eye protection.")
R(p, "Everyone wearing eye protection.", "Everyone wearing eye protection if there is a fragmentation risk (6.5).")
d.reply(21, "Done, and section 6.5 defines fragmentation risk. Note that Justin's edit to 6.2 requires safety glasses "
        "for every cycle, which conflicts with this. I rewrote 6.2 to match your version, with \"if you are not "
        "sure, wear them\". Please settle it between you.")

p = P("Release controller asks \"Ready?\" and hears")
R(p, "\"Ready\" from each person present.", "\"Ready\" from the spotter, who has checked that nobody is in the "
  "exclusion zone.")
d.reply(22, "Done here and in 12.1: only the release controller and the spotter give the calls, and the spotter "
        "keeps the exclusion zone clear. I used \"spotter\" rather than \"clearer\"; it is the usual word for this "
        "role.")

# --------------------------------------------------------------------------
# 1.3 After the test drop + repeat drops
# --------------------------------------------------------------------------
h = P("After every drop", exact=False, nth=0) if False else None
for p_ in d.paragraphs():
    if ptext(p_).strip() == "1.3 After every drop":
        h = p_
        if p_.find(w("pPr") + "/" + w("pStyle")) is not None and \
                p_.find(w("pPr") + "/" + w("pStyle")).get(w("val")) == "Heading2":
            break
R(h, "3 After every drop", "3 After the test drop, and during repeat drops")
d.reply(24, "Done. 1.3 is now the check after the test drop, plus four rows for repeat drops and automatic runs with "
        "the setup unchanged. Section 12.4 describes the test drop and when a new one is needed: after any change "
        "to the setup, or a problem that needs someone to reach into the tower.")
last = row("Drop recorded in the test log.")
cb = 0
r1 = d.insert_row_after(last, [None, "Test drop passed: repeat drops or an automatic run may follow with the same "
                               "setup. Any change to the setup, or a problem that needs someone to reach into the "
                               "tower, means a new test drop.", "12.4"], checkbox_col=cb)
r2 = d.insert_row_after(r1, [None, "Repeat drops: at least one authorized operator stays in the room and watches the "
                             "tower for every drop, including automatic runs.", "12.4, 16.1"], checkbox_col=cb)
r3 = d.insert_row_after(r2, [None, "Repeat drops: nobody inside the exclusion zone; eye protection on if there is a "
                             "fragmentation risk.", "6"], checkbox_col=cb)
r4 = d.insert_row_after(r3, [None, "Repeat drops: TP4 captures checked every [N] drops. Stop the run with [STOP] on "
                             "the control box if anything looks or sounds wrong.", "13, 15"], checkbox_col=cb)

# --------------------------------------------------------------------------
# 1.4 End of session
# --------------------------------------------------------------------------
p = P("Controller and machine power off.")
R(p, "Controller and machine power off.", "Control box and machine power off.")
p = P("Safety key removed and stored at")
R(p, "Safety key removed and stored at [location].",
  "Both safety keys out of the safety box and in the key holder at [location] (Appendix G).")
d.reply(30, RS.KEY_HOLDER_REPLY)
p = P("Air supply closed and vented. Gauge reads 0 psi.")
d.insert_row_after(d.row_of(p), [None, "Bungee cords detached, if used.", "5.3, 16.3"], checkbox_col=0)

# --------------------------------------------------------------------------
# 2. Purpose
# --------------------------------------------------------------------------
p = P("This SOP describes how to set up, run and shut down drop tests")
R(p, "insure ", "ensure ")

# --------------------------------------------------------------------------
# 3. Definitions and roles
# --------------------------------------------------------------------------
p = P("The block that the hoist raises, the latch holds and releases")
R(p, "The block that the hoist raises, the latch holds and releases, and the brakes catch, with everything "
  "fastened to it. The specimen sits on it.",
  "The metal block that the hoist raises, the latch holds and releases, and the brakes catch, with everything "
  "fastened to it. The specimen sits on it. Shock machines in general call it the carriage. Its top surface (the "
  "table) is 9.06 in by 9.06 in (M23 data sheet). [Height: ___ in. Mass, with the base plate: ___ lb. Measure "
  "both.]")
d.reply(1042640454, "Added \"metal block\", the table size from the M23 data sheet (9.06 in by 9.06 in), and "
        "placeholders for its height and mass. Nobody has recorded either, so they need measuring; both are on the "
        "list of numbers to check.")

p = P("Two pins that go through cross-holes in the guide rods")
tr_pins = d.row_of(p)
R(cell_p(tr_pins, 0), "Guide-rod locking pins", "Safety keys (guide-rod locking pins)")
R(p, "Two pins that go through cross-holes in the guide rods to hold up the raised drop block while someone works "
  "under it, for example, to change the absorber mat. When not in use, they sit in their housing, which is part of "
  "the tower's safety circuit (Figure 5).",
  "The two Klein 601-6 screwdrivers (3/16 in) that plug into the safety box (Figure 5 (b)). With both keys in the "
  "box, the tower can run. With either key out, it should not raise or release (checked in 7.1). The same keys go "
  "through the cross-holes in the guide rods to catch a raised drop block while someone works under it, for "
  "example to change the absorber mat (7.2).")
sbox = d.insert_row_after(tr_pins, ["Safety box", "The white box on the shelf by the tower [confirm] with two holes in "
                                    "its front that the two safety keys plug into. It is part of the tower's safety "
                                    "circuit (Figure 5 (b))."])

p = P("Raises the drop block to the drop height. [Confirm: chain hoist")
tr_h = d.row_of(p)
R(p, "Raises the drop block to the drop height. [Confirm: chain hoist on the top of the frame.]", RS.LIFT_DEF)

p = P("Holds the drop block at the drop height until release.")
tr_l = d.row_of(p)
R(p, "Holds the drop block at the drop height until release. The release hook is part of it.",
  "The release hook on the hoist's crosshead that holds the drop block at the drop height and lets it go on "
  "release. It closes under gravity onto the post on the drop block.")

p = P("The material in the drop block strikes at the bottom")
R(p, "The material in the drop block strikes at the bottom, which shapes the shock pulse clear: felt, cardboard or "
  "polyurethane sheet in this project.",
  "The material on the " + RS.BASE_TERM + " that the drop block strikes. It sets the shape of the shock pulse "
  "(section 5.3). Felt, cardboard and polyurethane sheet have been used.")
tr_abs = d.row_of(p)
d.insert_row_after(tr_abs, [RS.BASE_TERM[0].upper() + RS.BASE_TERM[1:],
                            "The heavy stationary block at the bottom of the tower that the drop block strikes. "
                            "The absorber sits on it."])

p = P("Elastic cords that can be attached to the drop block to pull it down")
R(p, "They store energy while the drop block is raised.",
  "They stretch as the drop block is raised, and that stored energy speeds up the drop block when it is "
  "released, so it hits the absorber faster than free fall from the same height would allow. When to use them: "
  "section 5.3.")
d.reply(2130305688, "Added a \"Bungee cords\" part to section 5.3 (now \"Setup types\"): what they do, when to use "
        "them, and when to leave them off, including your point that without them the drop block falls freely with "
        "nothing pre-tensioned, which gives cleaner and more repeatable data. Attaching and removing them is a "
        "placeholder because nothing in the records describes it.")
d.reply(421802887, "Explained in the definition in section 3 and in 5.3: the stretched cords add a downward pull, so "
        "the drop block hits faster than free fall from the same height. That reaches a higher impact speed "
        "(velocity change) than the tower's height allows on its own.")

p = P("[Confirm: the key in the System Power OFF/ON/START switch")
tr_k = d.row_of(p)
R(cell_p(tr_k, 0), "Safety key", "Power key")
R(p, "[Confirm: the key in the System Power OFF/ON/START switch on the TouchTest Shock console (Figure 4). Describe "
  "what it disables.]",
  "The key in the System Power OFF/ON/START switch on the control box (Figure 4). It is not one of the safety "
  "keys. [Confirm what it disables, and whether it is taken out at the end of the session.]")

p = P("The one person who controls the release for a drop (section 12.1).")
tr_rc = d.row_of(p)
R(p, "The one person who controls the release for a drop (section 12.1).",
  "The person who runs the control box and controls the release for a drop (section 12.1).")
ctrl = d.insert_row_after(tr_h, ["Control box", "The Lansmont TouchTest Shock console (Figure 4). Its touch screen "
                                 "sets the drop height, the number of drops for an automatic run and [other "
                                 "settings], and raises and releases the drop block. It shows a message when a "
                                 "safety key is out of the safety box [confirm the message]."])
d.reply(56, "Added a \"Control box\" row (the TouchTest Shock console: sets the drop height, the number of drops and "
        "so on) next to the hoist and the latch. This row, \"Release controller\", is the person running the "
        "drop, so I kept it and reworded it to say that person runs the control box.")
spot = d.insert_row_after(tr_rc, ["Spotter", "The second operator during setup, setup changes and the test drop. "
                                  "Keeps the exclusion zone clear, answers \"Ready\", and calls \"Stop\" if needed "
                                  "(section 12.1)."])
td = d.insert_row_after(spot, ["Test drop", "The first drop after any change to the setup (specimen, sensors, "
                               "fixture, absorber, bungee cords, drop height or TP4 settings), checked before and "
                               "after (checklists 1.2 and 1.3, section 12.4)."])
rp_ = d.insert_row_after(td, ["Rest position", "Where the control box parks the drop block when the tower is powered "
                              "on: about 1 in above the bottom, so the drop block is not resting on the absorber "
                              "there [confirm what holds it, and whether it settles when air or power is off]."])

p = P("The state the machine is left in when unattended (section 16.3).")
R(p, "The state the machine is left in when unattended (section 16.3).",
  "How the tower is left whenever nobody is attending it: drop block at its rest position, bungee cords detached, "
  "air supply off and vented, control box and machine power off, and both safety keys out of the safety box and "
  "in the key holder. Checklist 1.4 puts the tower in this state (section 16.3).")
d.reply(459438431, "Expanded the definition to list each part of the secure state: drop block position, bungee "
        "cords, air, power and the safety keys. Section 16.3 now refers to it instead of repeating it in a second "
        "table (Justin's comment there).")

p = P("Acceleration in multiples of standard gravity")
d.delete_row(d.row_of(p))
d.reply(57, "Deleted the row as suggested (shows as a tracked deletion).")

# roles
p = P("[name, for example Jeffrey Hill]")
R(p, "[name, for example Jeffrey Hill]", "Thayne Wagner [confirm]")
tr_sup = d.row_of(p)
R(cell_p(tr_sup, 2), "Approves this SOP, the operating limits, changes to either, and restarting after an incident. "
  "Receives incident notifications.",
  "Approves restarting after an incident and receives incident notifications (17.2). Approves this SOP with the "
  "lab or facility manager.")
d.insert_row_after(tr_sup, ["Lab or facility manager", "Jeff Hill", "Approves this SOP, the operating limits, and "
                            "any test outside them (section 8)."])
p = P("SOP owners")
R(p, "SOP owners", "SOP editors")
R(cell_p(d.row_of(p), 2), "the test log and the incident register up to date",
  "the session log, and the maintenance and incident record (Appendix E) up to date")
p = P("Holds the safety key during the drop sequence, gives the calls, releases the drop block.")
R(p, "Holds the safety key during the drop sequence, gives the calls, releases the drop block.",
  "Runs the control box, gives the calls and releases the drop block.")
p = P("Watches the exclusion zone and the cables during drops")
tr_obs = d.row_of(p)
R(cell_p(tr_obs, 0), "Observer", "Spotter")
R(cell_p(tr_obs, 1), "[optional or required]", "Second operator: required for setup, setup changes and the test drop")
R(p, "Watches the exclusion zone and the cables during drops and calls \"Stop\" if needed.",
  "Keeps the exclusion zone clear, answers \"Ready\", watches the cables during drops and calls \"Stop\" if needed.")

# --------------------------------------------------------------------------
# 4. Scheduling
# --------------------------------------------------------------------------
p = P("Get your BYU email added to the")
d.reply(58, RS.CALENDAR_REPLY)
p = P("Figure 1. CB 152A workspace and storage")
R(p, "Photos: Marcus Madsen, issue #115, 2026-10-13.", "Photos: Marcus Madsen, 2026-10-13.")

# --------------------------------------------------------------------------
# 5. Equipment
# --------------------------------------------------------------------------
p = P("Values from the Lansmont M23 data sheet (October 2025 revision)")
R(p, "Values from the Lansmont M23 data sheet (October 2025 revision) as transcribed in the equipment notes. "
  "Confirm each one against the lab's machine and its manual, and fill in the blanks",
  "Values from the Lansmont M23 data sheet (October 2025 revision). We need help from Jeff Hill and his lab to "
  "fill in the blanks and to check the existing numbers against the lab's machine and its manual")
d.reply(60, "Added the note. Every value and blank in this table is also on the separate \"numbers to check\" list "
        "that comes with this revision.")
p = P("[Where the M23 and TP4 manuals are kept.")
R(p, "[Where the M23 and TP4 manuals are kept. The TP4 Quick Start Guide and User's Guide were attached to the "
  "GitHub issue that started the drop-test protocol.]",
  "Digital copies on a USB stick in the drawer under the Smash Lab computer [confirm, and list which manuals are "
  "on it]")
d.reply(61, "Updated the row to say the manuals are on the USB stick in the drawer under the tower computer, with a "
        "note to confirm which manuals are on it.")
p = P("[Equipped? Is it the round button on the console? See section 14.]")
R(p, "[Equipped? Is it the round button on the console? See section 14.]",
  "[Equipped? Ask Jeff Hill. The round gray button at the top left of the control box (Figure 4) has "
  "twist-to-release arrows, as emergency stops usually do, but emergency stops are normally red on yellow. See "
  "section 14.]")
p = P("Plant air at 90 psi (6.2 bar)")
R(p, "[Regulator setting used in the lab.]", "[Regulator setting used in the lab; section 10 says 80 to 120 psi.]")

# 5.2 Instrumentation
p = P("Channel use in the 2026 campaigns, from the TP4 settings")
R(p, "Channel use in the 2026 campaigns, from the TP4 settings re-entered on 2026-08-18 (Figure 8) and the "
  "per-campaign records on PR #86. The Dytran model and serial number are from PR #74; the CH5 model is read off "
  "its case (Figure 1 (c)). Ranges, shock ratings and calibration dates go in the table in section 9.2.",
  "The lab's accelerometers are listed with their ratings in section 9.2, and the data recorder is a Lansmont TP4 "
  "[serial; where it sits]. Which sensor goes on which channel depends on the experiment: write it in the test plan "
  "and the session log. Appendix F records the channel and sensor settings of past experiments, with the reasons "
  "for them. The table below is one example.")
d.reply(62, "Done. I removed every pull request and issue reference from the document. 5.2 now says where to find "
        "the sensor list (9.2) and points to a new Appendix F, \"Channel and sensor settings from past "
        "experiments\". Each entry there gives the date, the scope of the experiment, the settings, and why they "
        "were chosen. The 2026 tensegrity campaign is the first entry. The TP4 screen photo and the trigger details "
        "that Justin flagged as lab-specific in section 11 moved there too.")
tbl52 = d.table_of(P("Top vertex of the specimen, in the printed key seat"))
tbl52_copy = d.clone_inserted(tbl52)
d.delete_table(tbl52)

# 5.3 Setup types
h = P("5.3 Fixture and absorber")
R(h, "Fixture and absorber", "Setup types: holding the specimen, absorbers and bungee cords")
_old53 = [P(txt) for txt in ("Specimens sit on an acrylic base plate on the drop block and are tied down",
                              "Absorber mats used so far")]
for _p in _old53:
    d.delete_paragraph(_p)
# MM already deleted the two following bullets; their marks stay deleted.
anchor = _old53[-1]
num_53 = d.new_num()
items = []
L = lambda spec, style="ListBullet", **kw: dict(spec=spec, style=style, **kw)  # noqa: E731
lbl = lambda spec: dict(spec=spec, style="SOPLabel")  # noqa: E731
body = lambda spec: dict(spec=spec, style=None)  # noqa: E731
items += [
    body("Choose the setup for what the test needs to show. These are the setups used so far, with examples; a new "
         "kind of setup needs approval first (section 8)."),
    lbl("Holding the specimen"),
    L("Fixed to the drop block: the specimen is tied, clamped or bolted to the base plate and moves with the drop "
      "block, so it gets the same shock pulse at its base on every drop. Use this when you want a repeatable input. "
      "Example: tensegrity specimens with their bottom vertices tied to the plate bolts of an acrylic base plate with "
      "cords (Figure 3)."),
    L("Loose, to imitate a free drop: the specimen sits on the drop block without being fixed. With bungee cords "
      "attached, the drop block is pulled down faster than free fall, so the specimen separates from it, falls "
      "freely, and lands on the drop block, more like an object dropped on the floor. Contain it (for example in a "
      "cage) so it cannot leave the drop block, and treat it as a fragmentation risk (6.5). Example: in early tests "
      "with bungee cords, an untied specimen lifted off the base and landed out of line."),
    L("In a cage: two acrylic plates on four threaded rods hold the specimen between them. Check that the top plate "
      "cannot tilt (one early cage plate could tilt about 25°)."),
    lbl("Absorber (programmer)"),
    L("The absorber sets the shape of the shock pulse. For the same drop height (the same impact speed), a thin or "
      "stiff absorber stops the drop block in a shorter time, which gives a higher peak acceleration and a shorter "
      "pulse with more high-frequency content. A thick or soft absorber gives a lower peak and a longer pulse, so "
      "less of the high-g, high-frequency shock reaches the top of the drop block and the specimen. The drop height "
      "mainly sets the velocity change."),
    L("Examples used before: 4 felt sheets plus 1 cardboard sheet; 1/4 in polyurethane sheet (McMaster 8514K521); "
      "1/2 in polyurethane sheet (McMaster 8514K625). Polyurethane can stick to the drop block (9.1)."),
    lbl("Bungee cords"),
    L("What they do: the cords stretch as the drop block is raised and pull it down when it is released, so it hits "
      "the absorber faster than free fall from the same height would allow."),
    L("When to use them: when the test needs a higher impact speed than the drop height alone gives, or a loose "
      "specimen should separate from the drop block (above). Bungee cords need approval (section 8)."),
    L("When to leave them off: when you do not need the extra speed. Without them the drop block falls freely and "
      "nothing is pre-tensioned, which gives cleaner, more repeatable data."),
    L("Attaching and removing: [describe, with the drop block at its rest position]. They store energy whenever the "
      "drop block is above its rest position, so detach them before anyone works near the drop block (7.2), and "
      "before leaving the tower (16.3)."),
]
new53 = d.add_paragraphs_after(anchor, items)
# Marcus deleted the old "Bungee cords" bullet's text and paragraph mark but left the label, which would
# end up in front of the 5.4 heading once his changes are accepted
_bl = P("Bungee cords:", exact=True)
d.delete_text(_bl, "Bungee cords: ")
# MM deleted bullets that followed; nothing else to do.
d.reply(63, "Rewrote 5.3 as \"Setup types\": fixed to the drop block, loose to imitate a free drop (with bungee "
        "cords), and in a cage. Each says why you would choose it, with an example from past tests, and the "
        "absorber and bungee cords have their own parts. The record of what was used and when now lives in the "
        "appendices.")
d.reply(64, "Added to 5.3. You are right that frequency is involved: for the same drop height, a thinner or stiffer "
        "absorber gives a shorter, higher-g pulse with more high-frequency content. A thicker or softer one gives a "
        "longer, lower pulse, so less of the high-g shock reaches the top of the drop block. The drop height mainly "
        "sets the velocity change.")

p = P("[Replace Figure 3 with a photo of the setup approved for this SOP")
R(p, "after the corrective actions in section 17.3 are in place", "after the corrective actions in Appendix E are in "
  "place")
p = P("Figure 3. Example of a prepared setup (2026-08-06)")
R(p, " (copy in the repository)", "")

# --------------------------------------------------------------------------
# 6. Hazards and PPE
# --------------------------------------------------------------------------
p = P("Ejected parts: broken specimens, loose sensors, fixture pieces")
R(cell_p(d.row_of(p), 2), "6.2, 6.3, 9", "6.2, 6.3, 6.5, 9")
p = P("Everyone in CB 152A")
R(p, "Everyone in CB 152A  must wear safety glasses from the initial rase of the block to the completion a cycle: "
  "when the block has come to a rest for the last time. .",
  "When there is a fragmentation risk (section 6.5), everyone in CB 152A wears impact-rated safety glasses (marked "
  "Z87+) from the first raise of the drop block until it comes to rest after the last drop. If you are not sure "
  "whether there is a fragmentation risk, wear them.")
d.comment_text(p, "When there is a fragmentation risk", "Justin's edit made safety glasses required for every cycle; "
               "Marcus's comments (1.1, 1.2) want them only when there is a fragmentation risk. I followed Marcus's "
               "version and added \"if you are not sure, wear them\". Please pick one. I also put back \"impact-rated "
               "(Z87+)\": the next item still refers to it, and glasses without the rating are not safety glasses.")
p = P("If viewing operation close to the")
R(p, "eclushion", "exclusion")
p = P("Spare safety glasses are kept at [location].")
R(p, "Visiders should be instructed to were safety glasses if vewing Visitors get a pair before entering.",
  "Visitors who will watch a test get a pair before entering.")
d.reply(104, "I could not find a storage place in any of the records, so the [location] placeholder stays and is on "
        "the list of things to confirm. A box on the shelf next to the tower computer would keep them where the "
        "checklist is used.")
p = P("It is the responsibility of the person operating the tower to ensure the complete of all present.", nth=0)
R(p, "5. It is the responsibility of the person operating the tower to ensure the complete of all present.",
  "The person operating the tower makes sure everyone present is wearing them when they are required.")
d.restyle(p, "ListBullet", drop_num=True)
d.restyle(P("How it is verified", nth=1), "SOPLabel", drop_num=True)  # 6.2's label, turned into a list item

# 6.3
p = P("Exclusion zone: ")
R(p, "at least one meter", "at least 1 m (about 3 ft)")
R(p, "regen", "region")
R(p, "initial rase of the block to the completion a cycle: when the block has come to a rest for the last time.",
  "first raise of the drop block until it comes to rest after the last drop.")
d.add_paragraphs_after(p, [dict(spec="[Add a photo of the marked exclusion zone here.]", style=None)])
p = P("recording device in used inside the")
R(p, "in used", "is used")
R(p, "(a remote was bought partly for this, issue #91)", "")
p = P("It is the responsibility of the person operating the tower to ensure the e")
R(p, "It is the responsibility of the person operating the tower to ensure the exclusion zone is clear during "
  "operation.", "The person operating the tower makes sure the exclusion zone is clear during operation. During "
  "setup and the test drop, the spotter does this (12.1).")
d.restyle(p, "ListBullet", drop_num=True)
p = P("Ensure all in")
R(p, "Ensure all in CB 152A are aware that a test is about to begin before starting a cycle.",
  "Before starting a drop or a run, tell everyone in CB 152A that a test is about to begin.")

# 6.4 Hearing protection
h = P("6.4 Hearing protection")
d.restyle(h, "Heading2")
p = P("If tests repeatedly exceed a volume of 85 dB.")
R(p, "If tests repeatedly exceed a volume of 85 dB.",
  "Hearing protection is required when the sound level averaged over a session is above 85 dBA. One impact is "
  "much louder than the average, so judge by the session: a long automatic run is more likely to need it than a "
  "few single drops. A practical sign is having to raise your voice to be heard by someone an arm's length away.")
d.restyle(p, None)
q = P("Hearing protection should also be considered if the volume of tests")
R(q, "Hearing protection should also be considered if the volume of tests regularly approaches 85 dB.",
  "[Measure the level once at the operator's position during an automatic run with a sound level meter (the free "
  "NIOSH SLM phone app is enough), and record it here.]")
d.restyle(q, None)
d.comment_text(p, "85 dBA", "Technical fix: 85 dB is the limit for the level averaged over a working day (85 dBA, "
               "time-weighted), not for single impacts. One drop can be well above 85 dB and still be fine. I "
               "rewrote the trigger in those terms and added a one-off measurement.")
num_64 = d.new_num()
for old, new in [
        ("1. If hearing protection is necessary, It must be worn from the initial rase of the block to the "
         "completion a cycle: when the block has come to a rest for the last time",
         "When hearing protection is required, wear it from the first raise of the drop block until it comes to "
         "rest after the last drop."),
        ("2. both ear plug or earmuff styles of hearing protection should be suitable for this application",
         "Earplugs or earmuffs are both suitable."),
        ("3. It is the responsibility of the person operating the tower to ensure the complete of all present.",
         "The person operating the tower makes sure everyone present is wearing it when it is required.")]:
    p = P(old[:40])
    R(p, old, new)
    d.restyle(p, "ListNumber", num_id=num_64)
p = P("Anyone in the room is not wearing hearing protection")
R(p, "Anyone in the room is not wearing hearing protection while the volume of operation exceeds 85 dB.",
  "Hearing protection is required and anyone in the room is not wearing it.")
# empty list paragraph JB left after 6.4
for p_ in d.paragraphs():
    if ptext(p_) == "" and p_.getprevious() is not None and \
            "Hearing protection is required and anyone" in ptext(p_.getprevious()):
        d.delete_paragraph(p_)
        break

# 6.5 Fragmentation risk (new)
anchor = P("Hearing protection is required and anyone in the room is not wearing it.")
while anchor.getnext() is not None and anchor.getnext().tag == w("p") and \
        ptext(anchor.getnext()).strip() == "":
    anchor = anchor.getnext()
num_65 = d.new_num()
req_box = d.table_of(P("What this section must cover: Specify required protection for operators"))
frag = d.add_paragraphs_after(anchor, [
    dict(spec="6.5 Fragmentation risk", style="Heading2"),
    body("A drop has a fragmentation risk when it could break a part into pieces or throw a part. Decide before the "
         "test drop, write the answer in the session log, and use it for eye protection (6.2) and for the exclusion "
         "zone (6.3). Treat these as a fragmentation risk:"),
    L("Brittle materials that can shatter: glass, ceramics, cast acrylic and other rigid plastics, and many "
      "3D-printed parts (PLA, resin)."),
    L("Parts stacked on each other or pinched between rigid surfaces, where the impact can crush or chip them."),
    L("Prestressed or spring-loaded specimens, such as tensegrity structures, whose stored energy can throw pieces "
      "when a strut or cable breaks."),
    L("Loose or caged specimens (5.3), and any drop that is expected to break the specimen."),
    L("The test drop of a new or changed setup, until it has shown that the parts and sensors stay in place."),
    body("If you are not sure, treat it as a fragmentation risk."),
])
d.comment_on(frag[0].find(w("ins")), frag[0].find(w("ins")), "New section, as Marcus asked in 1.1. The technical name "
             "for the hazard is a projectile or flying-particle hazard; I kept \"fragmentation risk\" because the "
             "team already uses it. The last two bullets are my additions: tensegrity specimens are prestressed, "
             "and the test drop is when unproven parts are most likely to come loose. Reject either if you "
             "disagree.")

# --------------------------------------------------------------------------
# 7.1 Safety key procedure
# --------------------------------------------------------------------------
h = P("7.1 Safety key procedure")
R(h, "Safety key procedure", "Safety keys")
R(P("7. Safety key and the raised mass", exact=True), "Safety key and", "Safety keys and")
p = P("safety keys from [the System Power key switch on the console")
R(p, "Remove one of the safety keys from [the System Power key switch on the console (Figure 4), confirm] before any "
  "work on the machine: mounting a specimen or sensor, adjusting cables, changing the absorber mat, inspecting, "
  "cleaning or troubleshooting.",
  "Pull the safety keys out of the safety box (Figure 5 (b)) before reaching under the drop block, before "
  "maintenance, cleaning or troubleshooting, and in an emergency. Taking one key out stops the tower; take both "
  "when they are needed in the guide rods (7.2).")
d.reply(260, "Done: \"safety keys\" is plural throughout, and section 3 now defines the safety keys (the two "
        "screwdrivers), the safety box, and the power key in the control box, which is a separate thing. The "
        "template had wrongly assumed the safety key was the power key.")
setup = d.add_paragraphs_after(p, [dict(spec="Setup on top of the drop block (mounting a specimen or sensor, "
                                         "adjusting cables) may be done with the keys in and the drop block at its "
                                         "rest position. While anyone's hands are on the drop block, nobody touches "
                                         "the control box; the person at the drop block says when they are clear.",
                                         like=p)])
p = P("The person working on the machine keeps the key")
R(p, "keeps the key [in a pocket or on a lanyard] until the work is done",
  "keeps the safety keys that are not in the guide rods in a pocket or on a lanyard until the work is done")
R(p, "else reinserts it.", "else puts them back.")
d.reply(264, "Made official: brackets and placeholder shading removed.")
p = P("Reinsert the key only when everyone is out of the exclusion zone")
R(p, "Reinsert the key only when everyone is out of the exclusion zone, tools and loose items are off the machine, "
  "both locking pins are back in their housing (section 7.2), checklist 1.2 is complete up to the \"Ready?\" call, "
  "and the person who held the key agrees.",
  "Put the keys back in the safety box only when everyone is out of the exclusion zone, tools and loose items are "
  "off the machine, neither key is left in a guide rod (7.2), and the person who held the keys agrees.")
p = P("At the start of each session, and after any maintenance or wiring change")
R(p, "with the key out and the drop block resting on its supports: press the hoist raise button on the controller "
  "screen. The block must not move.",
  "with the drop block at its rest position, pull one safety key out of the safety box. The control box should "
  "show [the message it gives; add a photo] until the key is back in and the message is cleared by [how]. Press "
  "the raise button on the control box screen: the drop block must not move.")
d.reply(267, RS.KEYS_OUT_REPLY)
p = P("With the key out, operate the release control")
R(p, "With the key out, operate the release control [describe how to test this safely, for example with the latch "
  "empty]. The latch must not open.",
  "With the key out, press the release control [describe how to test this safely, for example with the hook "
  "empty]. The hook must not open.")
p = P("With a locking pin out of its housing, the tower must not raise or release")
R(p, "With a locking pin out of its housing, the tower must not raise or release . In July and August 2026, the tower "
  "dropped with its pins out of the housing because the safety had not been set up properly (issue #92).",
  "Repeat with the other key out. If the tower raises or releases with either key out, a setting in the control "
  "box is wrong. This has happened before and was fixed by setting up the emergency stop in the control box "
  "settings (Appendix D).")
d.reply(272, "Done: no issue number or dates. It now says a control box setting was wrong and was fixed by setting "
        "up the emergency stop in the settings, which is your description from your section 13 comment. Appendix D, "
        "Troubleshooting, has a placeholder for the exact setting name.")
p = P("The hoist raises or the latch releases with the key out")
R(p, "The hoist raises or the latch releases with the key out, or with a locking pin out of its housing. The "
  "interlock is not working: tag the console \"Do not operate\", put the machine in the secure state, and notify "
  "the supervisor.",
  "The drop block rises or the hook releases with a safety key out of the safety box. The interlock is not "
  "working: tag the control box \"Do not operate\", put the machine in the secure state, and notify the "
  "supervisor.")
p = P("The key is missing, or")
R(p, "The key is missing, or the second key is in use.", "A safety key is missing.")
p = P("Figure 4. TouchTest Shock console with the System Power key switch")
R(p, "Figure 4. TouchTest Shock console with the System Power key switch (top right) and the \"Do not operate (safety "
  "non-functional)\" tag used after the second locking pin broke, 2026-08-04. Photo: Marcus Madsen, issue #92.",
  "Figure 4. Control box (TouchTest Shock console): power key in the System Power switch (top right), round gray "
  "button (top left, possibly an emergency stop, section 14), and the \"Do not operate (safety non-functional)\" tag used when the "
  "interlock was not working. Photo: Marcus Madsen, 2026.")
p = P("Note: Removing the safety key does not hold up a raised drop block.")
R(p, "Removing the safety key does not hold up a raised drop block.",
  "Pulling the safety keys out of the safety box stops the tower, but it does not hold up a raised drop block.")

# --------------------------------------------------------------------------
# 7.2 Supporting the raised mass
# --------------------------------------------------------------------------
p = P("before working on it whenever possible.")
d.append_text(p, " The rest position is about 1 in above the bottom, so the drop block is still held up there: keep "
              "fingers out of the gap under it.")
d.reply(1079218283, "Added to 7.2 and as a new \"Rest position\" row in section 3: about 1 in above the bottom with "
        "the power on, so the drop block is held up there. Please confirm what holds it there and whether it "
        "settles when the air or power is turned off. That decides whether anyone may reach under it at the rest "
        "position.")
p = P("If it must stay raised (for example to change the absorber mat)")
R(p, "remove the safety key, then put both guide-rod locking pins through the cross-holes in the guide rods under "
  "the block (Figure 5 (a)).",
  "lower it to just above the cross-holes in the guide rods, pull both safety keys out of the safety box, and push "
  "one through the cross-hole in each guide rod under the drop block (Figure 5 (a)).")
p = P("If bungee cords are attached, [detach or relax them] before working near the block.")
R(p, "[detach or relax them]", "detach them")
p = P("When the work is done and everyone is clear, take both pins out")
R(p, "take both pins out and put both back in their housing (Figure 5 (b)). Count them out loud: two pins in the "
  "housing before the key goes back in.",
  "take both safety keys out of the guide rods and put both back in the safety box (Figure 5 (b)). Count them out "
  "loud: two keys in the box before the tower is run again.")
R(p, "cutting through at least one pin", "cutting through a key")
R(p, "above the pin.", "above the keys.")
p = P("Use only the approved pins (machined from Klein 601-6 screwdrivers")
R(p, "Use only the approved pins (machined from Klein 601-6 screwdrivers, 3/16 in, ",
  "Use only the approved safety keys (Klein 601-6 screwdrivers, 3/16 in, [describe how they were machined]). ")
d.delete_text(p, "issue #92). ")
R(p, "Replace a bent or cracked pin before use.", "Replace a bent or cracked key before use, and record it in the "
  "maintenance record (Appendix E).")
d.reply(281, "Removed.")
p = P("A second person checks that both pins are in the guide rods")
R(p, "both pins are in the guide rods before anyone reaches under the block, and that both are back in their housing "
  "before the key goes in.",
  "both safety keys are in the guide rods before anyone reaches under the drop block, and that both are back in "
  "the safety box before the tower is run.")
p = P("Record pin breakage and replacement in the log")
d.delete_paragraph(p)
d.reply(283, "Moved into item 6 of the procedure (replace a bent or cracked key and record it in the maintenance "
        "record, Appendix E).")
p = P("A pin is missing, bent or cracked.")
R(p, "A pin is missing", "A safety key is missing")
p = P("The block moves while the pins are being put in.")
R(p, "the pins are being put in", "the safety keys are being put in")
p = P("The tower can operate with a pin out of its housing (section 7.1).")
R(p, "with a pin out of its housing", "with a safety key out of the safety box")
p = P("A pin left in the guide rod during mat changes snapped when the block dropped")
R(p, "A pin left in the guide rod during mat changes snapped when the block dropped, 2026-07-30. A second pin broke "
  "on 2026-08-04, the tower turned out to run with its pins out of their housing, and use was halted until the "
  "safety was set up properly on 2026-08-05 (issue #92).",
  "A safety key left in a guide rod after a mat change snapped when the drop block was dropped onto it, and the "
  "tower has run with its keys out of the box because of a wrong control box setting (Appendix E).")
lab = P("A safety key left in a guide rod after a mat change snapped").getprevious()
if lab is not None and ptext(lab).strip() == "Sources and related records":
    R(lab, "Sources and related records", "Past problems")
p = P("Figure 5. Guide-rod locking pins.")
R(p, "Figure 5. Guide-rod locking pins. (a) Cross-hole in a guide rod under the raised drop block, with the air "
  "filter-regulators on the wall behind. (b) Both pins in their housing, the state required before a drop. (c) The "
  "pin that was left in and snapped, 2026-07-30. Photos: Marcus Madsen, issue #92, 2026-07-30 and 2026-08-12.",
  "Figure 5. Safety keys. (a) Cross-hole in a guide rod under the raised drop block, where a key goes to catch it, "
  "with the air filter-regulators on the wall behind. (b) Both keys in the safety box, the state required before a "
  "drop. (c) A key that was left in a guide rod and snapped. Photos: Marcus Madsen, 2026.")

# --------------------------------------------------------------------------
# 8. Approved operating limits
# --------------------------------------------------------------------------
p = P("The \"Used so far\" column comes from the campaign records on PR #86.")
R(p, "The \"Used so far\" column comes from the campaign records on PR #86. The approved limits are for the "
  "supervisor to set.",
  "Most of the values in this section still have to come from the M23 manual (digital copy on the USB stick in "
  "the drawer under the Smash Lab computer) or from Jeff Hill and Thayne Wagner. The \"Examples used in past "
  "tests\" column shows what has been run before; it is not a limit. The approved limits are for the lab or "
  "facility manager to set.")
d.reply(285, "Noted at the top of section 8, and every blank in the table is on the separate list of numbers to "
        "check.")
p = P("Used so far in this project")
R(p, "Used so far in this project", "Examples used in past tests")
d.reply(286, "Renamed to \"Examples used in past tests\", and the note above the table says it is not a limit.")
R(P("Some channels reached full scale in 2026 (section 17.3)"), "Some channels reached full scale in 2026 (section "
  "17.3)", "Some channels have reached full scale (Appendix E)")
R(P("Attached in the first drops, removed since"), "Attached in the first drops, removed since",
  "Used in early tests only")
p = P("A new limit, a new absorber, a new fixture or block, or bungee cords")
R(p, "need [the supervisor's] approval", "need approval from Jeff Hill")
d.reply(287, "Done: \"need approval from Jeff Hill\". He is also listed as lab or facility manager in the roles table, "
        "matching your entry in section 19.")

# --------------------------------------------------------------------------
# 9.1 Securing the block
# --------------------------------------------------------------------------
p = P("The drop block is held at the top by the release hook")
R(p, "Never close it by hand with the block unsupported.",
  "If it sticks open, it may be flipped closed by hand when nothing is under the drop block or in its path (see "
  "Appendix D if it keeps sticking).")
d.reply(289, "That line came from me when I wrote the template, not from the manual. I was being cautious because "
        "closing a hook by hand puts a hand at a pinch point next to a mass that can move. I rewrote it to your "
        "rule: flipping it closed by hand is fine when nothing is under the drop block or in its path.")
p = P("Parts fastened to the block: [describe the base plate and fixture fasteners")
R(p, "[describe the base plate and fixture fasteners: size, number, torque]. Mark each bolt with a paint-pen line "
  "across the head and the plate (witness mark).",
  "[describe the base plate and fixture fasteners: size and number]. Tighten them with a wrench [to ___ in-lb if "
  "a torque wrench is used]. Mark each bolt with a paint-pen line across the bolt head and the plate (a witness "
  "mark). If the bolt loosens and turns, the line breaks, which shows at a glance.")
p = P("The absorber mat lies flat and centered under the block.")
R(p, "center block as the drop block is raised", RS.BASE_TERM + " as the drop block is raised")
R(p, "falling onto the center block.", "falling onto the bare " + RS.BASE_TERM + ".")
R(p, "dusting the block with particles may fix the adherence issue.", RS.DUST_TEXT)
d.reply(290, RS.TERMS_REPLY)
p = P("drop: the hook is seen to be closed on the block")
R(p, "Before every first drop:", "Before the test drop:")
d.reply(304, "A witness mark (also called a torque stripe) is a paint-pen line drawn across a tightened bolt head and "
        "the surface it clamps. If the bolt loosens and turns, the line no longer lines up, so a loose bolt is "
        "visible without a wrench. Aircraft and race-car mechanics use them. I suggest using them on the base-plate "
        "bolts: one paint pen, and checking them becomes a glance. If the team would rather not, delete the three "
        "mentions (here, item 2 and the section 10 table).")
p = P("[Torque check every N drops or each session.]")
R(p, "[Torque check every N drops or each session.]", "At the start of each session, check the base-plate bolts with "
  "a wrench, or check that the witness marks line up.")
d.reply(305, "Yes, torque is how tightly a bolt is turned, measured with a torque wrench (in-lb or N m). The template "
        "asked for a torque value because bolts on a part that takes repeated impacts can work loose. No torque "
        "value is recorded for the base-plate bolts, so I replaced this with a plain wrench check at the start of "
        "each session, or a look at the witness marks. A specific value is only needed if you want every operator "
        "to tighten to the same number, and the accelerometer data sheet gives one if a sensor is stud-mounted "
        "(9.3).")
p = P("The hook does not close by itself")
R(p, "(it stuck open on 2026-07-22, section 14).", "(Appendix D).")
d.reply(306, "Removed the date. I added a maintenance and incident record (Appendix E) and put this event there, "
        "with the other dated events, so the record can keep growing.")

# --------------------------------------------------------------------------
# 9.2 Proper accelerometers
# --------------------------------------------------------------------------
d.reply(309, "Done as a separate document: \"Drop Tower SOP - numbers and locations to check\". It lists every number "
        "that should be checked against the machine or the manual, and every blank, with its section and page, and "
        "who or what can answer it.")
p = P("Set the TP4 so the expected peak stays below")
R(p, "The TP4 \"Full Scale\" column is the recorder's input range (10 V) divided by the sensitivity: 10 V / 1.059 "
  "mV/G = 9,442.9 G for CH5. It is not the sensor's rated range or its shock survival.",
  "The TP4 \"Full Scale\" column is the recorder's input range (10 V, TP4 User's Guide p. 23) divided by the "
  "sensitivity: 10 V / 1.059 mV/G = 9,442.9 G for CH5. It is not the sensor's rated range or its shock survival. An ICP sensor's output usually tops out at about 5 V [check its data sheet], so a sensor can "
  "saturate well below the TP4 full scale.")
d.reply(310, RS.FULLSCALE_REPLY)
for old in ("[calibrated 2023-04-20; due?]", "[2022 calibration sticker; due?]"):
    p = P(old)
    R(p, old, "Appendix E")
p = P("Calibration due")
R(p, "Calibration due", "Calibration")
d.reply(311, "Done: the dates moved to a sensor calibration record in Appendix E (calibration date, by whom, next "
        "due, certificate sensitivity), with blank rows to copy and reprint. The table here just points to it.")

# --------------------------------------------------------------------------
# 9.3 Accelerometer installation and handling
# --------------------------------------------------------------------------
p = P("Mounting method for each location:")
R(p, "Bare wax and press fits have let sensors fall off (section 17.3).",
  "Use the accelerometer housing (9.5) wherever it fits. Wax or a press fit is fine inside the housing, as long "
  "as the cable wrap keeps the sensor from moving far enough to snag. On their own, bare wax and press fits have "
  "let sensors fall off.")
d.reply(313, "Reworded that way: wax or a press fit is fine inside the housing, as long as the sensor cannot move "
        "far enough to snag. Bare wax or a press fit on its own is not.")
p = P("Top-vertex sensor: seat it fully in the printed key seat")
R(p, " (half-seated sensor, taped entrance)", "")
p = P("Handle a sensor by its housing, never by its cable")
R(p, " (PR #67)", "")
d.reply(315, "Removed, along with every other pull request and issue reference. Dated events now sit in the "
        "appendices (maintenance and incident record, past settings), so the procedures don't go out of date.")
d.reply(312, "Added section 9.5 for the housing and cable wrap, with placeholders for the part name, photos and "
        "steps. I wrote it so the purpose is clear: the wrap puts any pull on the cheap part of the cable, away "
        "from the sensor and its connector. 9.3 now points to it.")

# 9.4
p = P("The signal is intermittent: missing impacts, steps in the baseline, false triggers.")
d.append_text(p, " Usually a damaged sensor or cable, or a loose connection: check all three (Appendix D).")
d.reply(317, "Added a troubleshooting section (Appendix D) and pointed this line to it. Its first row is this "
        "symptom: check the sensor, the cable along its length, and both connectors.")
p = P("CH5 cable fault: intermittent for an hour on")
R(p, "(analysis)", "")
R(p, " (lab actions)", "")
lab = p.getprevious()
if lab is not None and ptext(lab).strip() == "Sources and related records":
    R(lab, "Sources and related records", "Past problems")
p = P("Sensor dragged out of the key seat by cable pull")
R(p, "Sensor dragged out of the key seat by cable pull, fixed by clamping the cable to a rod (run 1, run 2).",
  "A pull on its cable dragged the top sensor partly out of its key seat; the cable itself was not damaged. Clamping "
  "the cable to a rod fixed this (Figure 7 (a)). Figure 7 (b) is a different failure, where a cable broke at its "
  "connector.")
d.reply(319, "Clarified: the top sensor was pulled partly out of its seat and the cable was fine. The broken cable "
        "in Figure 7 (b) is the separate CH5 failure. I added a note in the caption to replace (a) with a photo of "
        "the approved setup.")
p = P("Figure 7. (a) Sensor cables tied along a cage rod")
R(p, "Photos: (a) Jinkwan Han, PR #67; (b) Marcus Madsen, issue #115.", "Photos: (a) Jinkwan Han; (b) Marcus "
  "Madsen. [Replace (a) with a photo of the approved cable routing with the housing and strain relief, section 9.5.]")

# 9.5 new section after Figure 7 caption
anchor = P("Figure 7. (a) Sensor cables tied along a cage rod")
num_95 = d.new_num()
s95 = d.add_paragraphs_after(anchor, [
    dict(spec="9.5 Accelerometer housing and cable strain relief", style="Heading2"),
    body("The accelerometers and the part of the cable next to the connector are fragile, and the sensors are "
         "expensive. The Smash Lab uses a standard 3D-printed housing [name, and where the print file is kept] that "
         "holds the accelerometer, with the cable wrapped around it so a pull on the cable loads the cheap part of "
         "the cable instead of the sensor and its connector."),
    lbl("Procedure"),
    dict(spec="[Step-by-step instructions with photos: seating the sensor in the housing, wrapping the cable, "
              "fixing the housing to the specimen or base plate.]", style="ListNumber", num_id=num_95),
    dict(spec="[Photo of a correctly wrapped sensor.]", style="ListNumber", num_id=num_95),
    lbl("How it is verified"),
    L("A light tug on the cable, away from the housing, does not move the sensor or load the connector."),
    lbl("Stop the test if"),
    L("The housing is cracked, the sensor moves in it, or the cable is not wrapped as shown."),
])

# --------------------------------------------------------------------------
# 10. Pre-test inspection
# --------------------------------------------------------------------------
p = P("Do this inspection with the safety key out and the drop block at rest")
R(p, "with the safety key out and the drop block at rest", "with the drop block at its rest position")
R(p, "mark each line in the bellow as it is completed.", "Mark each line in the table below as it is completed.")
tbl10 = d.table_of(P("Past problem", exact=True))
for tr in tbl10.findall(w("tr")):
    tcs = tr.findall(w("tc"))
    if len(tcs) >= 4:
        d.delete_cell_text(tcs[3])
d.reply(324, "Deleted the contents of the column (Word cannot track deleting a whole column, so after accepting, "
        "select the empty column and delete it). The dated events moved to the maintenance and incident record "
        "(Appendix E), and the problems themselves are covered in the troubleshooting table (Appendix D).")
d.reply(325, "See my reply to Marcus's witness-mark question in 9.1: they are not in use yet, but they would be a "
        "cheap way to see a loose bolt. Delete them here and in 9.1 if the team decides not to use them.")
p = P("Block, plate and fixture bolts tight; witness marks line up")
R(p, "(line between the fastener and the plate that indicated when the fastener is tight).",
  "(the paint line across each bolt head and the plate is unbroken, 9.1).")
p = P("Clean, lubricated per [the manual], no scoring")
R(p, "lubricated per [the manual]", "lubricated [lubricant and interval: ask Lansmont or Jeff Hill]")
d.reply(330, "Lansmont's data sheet doesn't give an interval either. I put this on the list of numbers to check (ask "
        "Lansmont support or Jeff Hill). Until then, Appendix D gives a practical trigger: re-grease when the drop "
        "block feels rough when raised, or its impact speed drops. The rods were cleaned and greased once when the "
        "drop block reached only 79 to 86 % of free-fall speed.")
p = P("Both in their housing; not bent or cracked")
R(p, "Both in their housing; not bent or cracked", "Both in the safety box; not bent or cracked")
R(cell_p(d.row_of(p), 1), "Guide-rod locking pins", "Safety keys")
p = P("[check per manual]")
R(p, "[check per manual]", "Catch the drop block after the test drop: one impact in the record (12.2). [Pad wear and "
  "adjustment: ask Lansmont or Jeff Hill.]")
d.reply(341, "Nothing in the data sheet either. I replaced the placeholder with a check you can do now (the brakes "
        "catch the drop block after the test drop, with one impact in the record) and left pad wear on the list of "
        "things to ask.")
p = P("No hissing or cracks; hoses secured; regulator")
R(p, "between 80 and 120 psi (5.5–8.2 Bar)", "between 80 and 120 psi (5.5 to 8.3 bar) [confirm in the M23 manual; "
  "the data sheet gives 90 psi]")
d.reply(342, "120 psi is 8.3 bar, not 8.2, and I replaced the en dash with \"to\" (the repo's style rule). The data "
        "sheet lists 90 psi plant air, so I added a note to confirm the range in the manual.")
p = P("Right mat for the plan; flat; not worn or compacted past")
R(p, "not worn or compacted past [limit]", "not torn, cracked or permanently compressed [by more than ___ mm]")
d.reply(348, "The manufacturer will not have this for felt or polyurethane sheet. I changed the check to "
        "something you can see (torn, cracked or permanently compressed). Section 15 adds a measurable trigger: "
        "replace the mat when the peak for a repeat of the same drop changes by more than [10 %].")
p = P("[test per manual, if equipped]")
R(p, "[test per manual, if equipped]", "[if equipped: ask Jeff Hill how to test it]")
d.reply(349, "Same as the emergency stop questions in section 14: on the list for Jeff Hill.")
p = P("Check in section 7.1 done")
R(cell_p(d.row_of(p), 1), "Safety key and pin interlock", "Safety key interlock")

# --------------------------------------------------------------------------
# 11. DAQ readiness
# --------------------------------------------------------------------------
p = P("Connections: each sensor cable goes to the")
R(p, "in table 5.2", "in the test plan")
p = P("Excitation: ICP on for every channel with an ICP sensor")
R(p, " (CH2 to CH5 in Figure 8)", "")
p = P("Trigger: channel [CH5], level [150 G]")
R(p, "Trigger: channel [CH5], level [150 G], pre-trigger [2 %], record time [100 ms], sample rate [1.25 MHz]. "
  "Trigger levels from 150 G to 1,000 G have been used. Set the level above the noise from raising the block and "
  "below the smallest real impact: at 500 G, 5 in drops did not trigger.",
  "Trigger: set the channel, level, pre-trigger, record time and sample rate for the experiment and write them in "
  "the session log. Set the level above the noise from raising the drop block and below the smallest real impact. "
  "Appendix F gives the settings used before and why.")
d.reply(360, "Agreed; I made it general and moved the specific numbers to Appendix F (past settings and the reasons "
        "for them), which is what Marcus asked for in his 5.2 comment.")
p = P("After the first drop: an impact is in the record, peaks are near the reference")
d.unmark_para_del(p)
R(p, "After the first drop:", "After the test drop:")
d.comment_text(p, "After the test drop:", "Justin: your edit deleted the paragraph mark at the end of this item. "
               "Accepted as it was, this item would merge into the \"Stop the test if\" label below. I removed "
               "that one paragraph-mark deletion; your deletion of the example sentence is untouched. I also turned "
               "the label back into a label.")
d.restyle(P("Stop the test if", nth=4) if False else p.getnext(), "SOPLabel", drop_num=True)
fig8_img = P("Figure 8. TP4 Recording Setup and Analog Channels screen").getprevious()
fig8_cap = P("Figure 8. TP4 Recording Setup and Analog Channels screen")
fig8_img_copy = d.clone_inserted(fig8_img)
fig8_cap_copy = d.clone_inserted(fig8_cap)
d.delete_paragraph(fig8_img)
d.delete_paragraph(fig8_cap)
d.reply(365, "Agreed: removed from section 11 and moved to Appendix F as an example of past settings.")

# --------------------------------------------------------------------------
# 12.1 Pre-drop checklist and communication
# --------------------------------------------------------------------------
p = P("At the start of the session, name one release controller")
R(p, "name one release controller and record the name in the log. Only that person inserts the safety key, raises "
  "the drop block, and releases it.",
  "name one release controller and, for setup and the test drop, one spotter, and record both names in the log. "
  "Only the release controller raises the drop block and releases it.")
p = P("The release controller completes checklist 1.2 items 1 to 5.")
R(p, "completes checklist 1.2 items 1 to 5.", "completes checklist 1.2 up to the \"Ready?\" call.")
p = P("The release controller asks \"Ready?\". Each person present answers \"Ready\".")
R(p, "Each person present answers \"Ready\". The DAQ operator answers \"Recording armed\" and the camera operator "
  "\"Camera rolling\".",
  "The spotter checks that nobody is in the exclusion zone and answers \"Ready\". Anyone else running the DAQ or a "
  "camera answers \"Recording armed\" or \"Camera rolling\".")
p = P("Automatic repeat runs (about 40 s per drop)")
R(p, "[define how the calls work, for example one call at the start of the run, the release controller stays at the "
  "controller for the whole run, and anyone entering the zone stops the run].",
  "one call starts the run, after the test drop has passed. The operator stays in the room and watches the tower "
  "for the whole run, and stops it with [STOP] on the control box if anyone enters the exclusion zone or anything "
  "looks or sounds wrong (12.4).")
p = P("The log names the release controller for each session and each handover.")
R(p, "names the release controller", "names the release controller and the spotter")

# 12.2
p = P("In two 60 in drops onto five felt sheets filmed at 960 frames per second")
d.delete_paragraph(p)
d.reply(1491249785, "Deleted. The rebound numbers belong with the example settings, not the procedure.")
p = P("Approach only when the brakes hold the drop block")
d.comment_text(p, "says", "Jinkwan: does \"the controller\" here mean the control box (its screen shows \"Ready\") or "
               "the release controller (the person says \"Ready\")? Section 3 now separates the two, so this should "
               "say which.")
fig9_img = P("Figure 9. Frames from a 60 in drop").getprevious()
fig9_cap = P("Figure 9. Frames from a 60 in drop")
rid9 = d.add_image("/tmp/sop-tools/fig9-3frames.jpg", "image10.jpg")
old_run = [r for r in fig9_img.iter(w("r")) if r.find(w("drawing")) is not None][0]
ext = next(old_run.iter("{%s}extent" % WP))
cx_old = int(ext.get("cx"))
cx_new = int(cx_old * 0.55)
cy_new = int(cx_new * 524 / 872)
new_run = d.drawing_run_like(old_run, rid=rid9, cx=cx_new, cy=cy_new)
d.delete_runs([old_run])
ins = d.make_ins()
ins.append(new_run)
fig9_img.append(ins)
R(fig9_cap, "Figure 9. Frames from a 60 in drop filmed at 960 frames per second: entry, contact, turnaround, rebound, "
  "brake catch at 86.5 ms, and hold. Figure: 60 in, 5 felt video analysis, PR #86.",
  "Figure 9. A 60 in drop filmed at 960 frames per second: contact, rebound 15 ms later, and the brakes catching "
  "the drop block 86.5 ms after contact. Wait until the drop block is held and everything has stopped moving "
  "before approaching. Video: tensegrity drop tests, 2026.")
d.reply(922637888, "Cut to three frames: contact, rebound and brake catch.")

# 12.4 new section (after 12.3's last paragraph)
anchor = P("The review is not done, or the previous drop was abnormal.")
num_124 = d.new_num()
s124 = d.add_paragraphs_after(anchor, [
    dict(spec="12.4 Test drop, repeat drops and automatic runs", style="Heading2"),
    lbl("Procedure"),
    dict(spec="After setting up, or after changing anything in the setup (specimen, sensors, fixture, absorber, "
              "bungee cords, drop height or TP4 settings), make one test drop with two operators present: the "
              "release controller and the spotter. Use checklist 1.2 before it and 1.3 after it.",
         style="ListNumber", num_id=num_124),
    dict(spec="If the test drop passes, repeat drops or an automatic run may follow with the same setup. One "
              "authorized operator may run them alone, but stays in the room and watches the tower for every drop "
              "(16.1).", style="ListNumber", num_id=num_124),
    dict(spec="Automatic run: set the drop height and the number of drops on the control box, check that the "
              "exclusion zone is clear, and start the run [describe the screens]. Stop it with [STOP] on the "
              "control box if anyone enters the exclusion zone, anything looks or sounds wrong, or the TP4 stops "
              "capturing.", style="ListNumber", num_id=num_124),
    dict(spec="A change to the setup, or a problem that needs someone to reach into the tower, means a new test "
              "drop.", style="ListNumber", num_id=num_124),
    lbl("How it is verified"),
    L("The session log records each test drop, who was present, and each automatic run."),
    lbl("Stop the test if"),
    L("The test drop shows a problem (section 13). Fix it and repeat the test drop."),
])

# --------------------------------------------------------------------------
# 13. Stop-work conditions
# --------------------------------------------------------------------------
p = P("Anyone present may call \"Stop\". After a stop: do not release, end any automatic run")
R(p, "[how], ", RS.STOP_HOW + ", ")
d.reply(366, RS.STOP_REPLY)
p = P("No eye protection when ")
R(p, "fragmentation risk has been evaluated", "there is a fragmentation risk (6.5)")
p = P("Hoist or latch works with the key out")
R(p, "Hoist or latch works with the key out", "Drop block rises or hook releases with a safety key out of the box")
R(cell_p(d.row_of(p), 2), "Tag out; supervisor (7.1)", "Tag out; supervisor (7.1). Usually a control box setting "
  "(Appendix D)")
d.reply(368, "Added to the troubleshooting table (Appendix D) and to 7.1: if the tower runs with a key out, the "
        "control box setting is wrong; it was fixed before by setting up the emergency stop in the settings. "
        "Please add the exact setting name in Appendix D.")
p = P("[Add]")
tr_add = d.row_of(p)
prev = tr_add.getprevious()
nr1 = d.insert_row_after(prev, ["Specimen comes loose or breaks unexpectedly", "Specimen leaves its position; "
                                "pieces on the table", "Re-assess the fragmentation risk (6.5) and how the specimen "
                                "is held (5.3)"])
nr2 = d.insert_row_after(nr1, ["Bungee cord damaged or detached", "Fraying; a cord off its anchor", "Replace; "
                               "supervisor if it came off during a drop (8)"])
nr3 = d.insert_row_after(nr2, ["Control box message you do not recognize", "Error or warning on the screen",
                               "Secure state; troubleshooting (Appendix D)"])
nr4 = d.insert_row_after(nr3, ["Absorber moved", "Mat shifted, or lifted with the drop block", "Re-seat it; dust it "
                               "if it sticks (9.1)"])
d.reply(369, "I added four rows to start from (specimen comes loose or breaks, bungee cord damaged, a control box "
        "message you do not recognize, absorber moved). The [Add] row is still there for Dr. Hill, Thayne and "
        "Jinkwan.")

# --------------------------------------------------------------------------
# 14. Failed release
# --------------------------------------------------------------------------
p = P("If the drop block does not release: do not reach under it")
R(p, "Remove the safety key from the safety box.", "Pull both safety keys out of the safety box.")
p = P("Unload the latch: lower the drop block with the hoist")
R(p, "Unload the latch: lower the drop block with the hoist [describe] onto [its rest position].",
  "Unload the hook: lower the drop block with the control box " + RS.LOWER_HOW + " to its rest position.")
R(p, "install the mechanical restraint (section 7.2)", "put the safety keys through the guide rods under it (7.2)")
d.reply(371, RS.HOIST_REPLY)
p = P("Interrupted test (power loss, air loss, DAQ crash")
R(p, "treat the drop block as raised and latched", "treat the drop block as raised and held by the hook")
p = P("Release hook that will not fall closed: follow the")
R(p, "Release hook that will not fall closed: follow the troubleshooting note (it wrongly calls the tower a custom "
  "build), with power and air off and the drop block supported. On 2026-07-22 a second lubrication fixed it "
  "(PR #86).",
  "Release hook that will not close by itself: see Appendix D (Troubleshooting).")
d.reply(374, "Done: the hook procedure from that note is now in the troubleshooting table (Appendix D). The document "
        "no longer links to anything outside it, except the training videos in section 18.")
d.reply(376, "Removed here. The date and the fix are in the maintenance and incident record (Appendix E), which has "
        "blank rows to keep adding to.")
p = P("Any failed release or interrupted test. Restart needs the supervisor's approval (17.2).")
R(p, "Any failed release or interrupted test. Restart needs the supervisor's approval (17.2).",
  "Any failed release or interrupted test. Find and fix the cause, and write it in the session log with the time "
  "and a short explanation. Restarting needs the supervisor's approval only if something was damaged or someone was "
  "hurt (17.2).")
d.reply(377, "Changed: the supervisor approves a restart only after damage or an injury. Every stop or failed release "
        "goes in the session log with the time and a short explanation; I added a row for it in Appendix B.")
p = P("[Is it the round button at the top left of the console in Figure 4?]")
R(p, "[Is it the round button at the top left of the console in Figure 4?]",
  "[Ask Jeff Hill. The round button at the top left of the control box (Figure 4) is a gray mushroom-head button "
  "with twist-to-release arrows. That is how emergency stops are usually built, although they are normally red on a "
  "yellow background. If it is one, describe what it cuts and how to reset it.]")
d.reply(379, "Added \"Ask Jeff Hill\" in the first row; the whole table is on his list. Looking closely at Figure 4, "
        "the round button is a gray mushroom-head button with twist-to-release arrows, which is how emergency stops "
        "are built (push to stop, twist to release). Emergency stops are normally red on yellow, though, so it needs "
        "confirming, along with what it cuts off.")

# --------------------------------------------------------------------------
# 15. Post-test inspection
# --------------------------------------------------------------------------
p = P("Check absorber wear and replace it")
R(p, "Check absorber wear and replace it at [limit].",
  "Check the absorber and replace it when it is torn, cracked or permanently compressed, or when the peak for a "
  "repeat of the same drop has changed by more than [10 %] from the first drop on that absorber.")
d.reply(382, "[limit] was my placeholder for when to replace a worn absorber mat. I replaced it with two checks: "
        "something you can see (torn, cracked, permanently compressed) and a measurable one (the peak for the same "
        "drop drifting by more than [10 %] from the first drop on that mat, which shows the mat has changed).")

# --------------------------------------------------------------------------
# 16. Leaving the machine
# --------------------------------------------------------------------------
p = P("An authorized operator stays in CB 152A, in sight of the tower")
R(p, "whenever the safety key is in", "whenever the safety keys are in the safety box")
p = P("Before stepping away for any length of time: stop the run")
R(p, "and take the safety key.", "and take one safety key with you.")
d.reply(392, "Agreed; I kept 10 min.")
p = P("Never leave a drop block held up by")
R(p, "Never leave a drop block held up by the latch alone.",
  "Never walk away from a raised drop block that is hanging on the release hook. Lower it to its rest position "
  "first.")
d.reply(397, "It meant: do not walk away while the drop block is raised and hanging on the release hook (the latch). "
        "Rewrote it in those words.")

p = P("Close the supply valve")
d.reply(400, "Nobody in the threads recorded these either, so they stay as placeholders and are on the list of "
        "locations to confirm on site.")
p = P("Check for residual pressure: the gauge reads 0 psi")
R(p, "Check for residual pressure: the gauge reads 0 psi and cycling the release valve with the key out releases no "
  "air.", "Check for residual pressure: the gauge reads 0 psi.")
d.reply(401, "Agreed it is a small hazard, but the SOP request asks how residual pressure is checked, so I kept one "
        "line: the gauge reads 0 psi. I removed the valve-cycling step, since with a safety key out the control box "
        "should not let the release operate anyway.")
p = P("The system may stay pressurized only while an authorized operator is present.")
R(p, "The system may stay pressurized only while an authorized operator is present.",
  "The system may stay pressurized while an authorized operator is present, and during a break of 10 min or less "
  "with the drop block at its rest position and one safety key out of the safety box (16.1).")
d.reply(406, "Added: a break of 10 min or less is allowed with the drop block at its rest position and one key out "
        "of the box, matching 16.1.")
p = P("The gauge does not fall to")
R(p, "ideal", "idle")

# 16.3: replace duplicated table with a reference
tbl163 = d.table_of(P("Required state"))
d.delete_table(tbl163)
first163 = P("What this section must cover: Define the required position of the drop mass")
box163 = d.table_of(first163)
nxt = box163.getnext()
d.add_paragraphs_after(nxt, [body("Leave the tower in the secure state (section 3) whenever nobody is attending it: "
                                  "work through checklist 1.4 in order. In short: drop block at its rest position "
                                  "(never left raised), bungee cords detached, air supply disconnected and vented "
                                  "with the gauge at 0 psi, control box and machine power off, both safety keys out "
                                  "of the safety box and in the key holder at [location], sensors in their cases, "
                                  "and the workspace cleared.")])
d.reply(425, "Agreed. I deleted this table and replaced it with a short paragraph that refers to checklist 1.4 and "
        "the definition of \"secure state\" in section 3. The SOP request asks for each part to be defined, and the "
        "paragraph still names them.")
d.reply(436, "That was my placeholder for the machine's electrical disconnect (the wall switch or breaker that cuts "
        "the three-phase supply). The deleted table had it; the location is on the list of things to confirm.")
d.reply(437, "Marcus asked (1.4) for a holder for the safety keys; that is now the storage location, and the "
        "[location] placeholder is where it gets mounted. See Appendix G.")
p = P("The last person to leave completes")
R(p, "checklist 1.4 in the log.", "checklist 1.4 and initials it in the session log.")

# --------------------------------------------------------------------------
# 17. Log
# --------------------------------------------------------------------------
p = P("The log is kept at [paper binder at the tower and/or file location].")
R(p, "[paper binder at the tower and/or file location]. ", "in a paper binder in the drawer by the drop tower "
  "[confirm which drawer]. ")
d.reply(440, "Done.")
p = P("Every session: date, drop ID")
R(p, "drop ID", "session ID (the TP4 session name)")
R(p, "release controller,", "release controller and spotter,")
d.comment_text(p, "session ID (the TP4 session name)", "Justin: I renamed \"drop ID\" to \"session ID\" here and in "
               "Appendix B, because it identifies a session (one sheet) rather than a single drop. The TP4 session "
               "name already has to be unique, so it can be the ID. See my replies in Appendix B.")
p = P("Every anomaly, error, damage, near miss or safety incident")
R(p, "immediate action, corrective action,", "immediate action, corrective action (and any change to this SOP),")

p = P("Notify [supervisor name, phone] at once")
R(p, "Notify [supervisor name, phone] at once, and do not resume testing until the supervisor approves it in the "
  "log, for:",
  "Notify the supervisor (Thayne Wagner [confirm], [phone]) at once, and do not resume testing until the supervisor "
  "approves it in the log, for:")
p = P("Any injury, however small.")
R(p, "Any injury, however small.", "Any injury that needs more than basic first aid. [Check BYU's injury reporting "
  "rules.]")
d.reply(445, "Agreed: only injuries that need more than basic first aid stop testing. Minor ones go in the log and "
        "are reported the same day (new list below). BYU may require all injuries to be reported, so there is a "
        "placeholder to check its rules.")
p = P("Any near miss: someone in the exclusion zone during a drop")
d.delete_paragraph(p)
d.reply(446, "Agreed. I moved near misses to a new \"record and report the same day\" list below, where testing can "
        "go on once the cause is corrected, unless the person refuses correction, which stops testing at once.")
p = P("A failed release, an unexpected drop, or a drop block that moves without a command.")
R(p, "A failed release, an unexpected drop,", "An unexpected drop,")
p = P("[Add or remove events.]")
more = d.add_paragraphs_after(p, [
    body("Record these in the log and tell the supervisor the same day. Testing may go on once the cause is "
         "corrected:"),
    L("Minor injuries that need first aid only."),
    L("Near misses: someone in the exclusion zone during a drop, or under a raised drop block without the safety "
      "keys in the guide rods. If the person refuses correction, stop testing and notify the supervisor at once."),
    L("A failed release or an interrupted test (section 14)."),
])

# 17.3
h = P("17.3 Previous incidents and preventive steps")
R(h, "Previous incidents and preventive steps", "Maintenance and incident record")
p = P("Each previous incident is matched to a preventive step in this SOP.")
R(p, "Each previous incident is matched to a preventive step in this SOP. Dates are when the incident was reported. "
  "[Review each line, add any incident not listed, and confirm the preventive step.]",
  "Record every incident, repair and maintenance task in the maintenance and incident record (Appendix E), and "
  "sensor calibrations in the calibration record there. Past incidents are listed there with the preventive step "
  "for each, which the SOP request requires.")
tbl173 = d.table_of(P("With bungee cords pulling the drop block faster than free fall"))
d.delete_table(tbl173)
d.reply(447, "Partly agreed. The SOP request requires that \"each previous incident should be addressed by a specific "
        "preventive step\", so the list can't disappear entirely. I deleted the table here (it was dated and full "
        "of references) and moved the incidents into the maintenance and incident record (Appendix E). There, each "
        "one keeps its preventive step, and new events can be added. 17.3 is now a two-sentence pointer.")

# --------------------------------------------------------------------------
# 18 / 19
# --------------------------------------------------------------------------
p = P("[The supervisor] approves this SOP and every later change.")
R(p, "[The supervisor] approves", "The lab or facility manager (Jeff Hill) and the supervisor approve")
for nth in (0, 1):
    pass
tbl19 = d.table_of(P("Signature"))
for tr in tbl19.findall(w("tr")):
    p0 = tr.findall(w("tc"))[0].find(w("p"))
    if ptext(p0).strip() == "SOP owner":
        R(p0, "SOP owner", "SOP editor")
d.reply(450, "Changed to \"SOP editor\" in both rows, and \"SOP editors\" in the roles table.")
lab_row = None
for tr in tbl19.findall(w("tr")):
    if "[Lab or facility manager]" in ptext(tr.findall(w("tc"))[0].find(w("p"))):
        R(tr.findall(w("tc"))[0].find(w("p")), "[Lab or facility manager]", "Lab or facility manager")
rev_tbl = d.table_of(P("Template drafted from the repository records"))
rows = rev_tbl.findall(w("tr"))
R(rows[1].findall(w("tc"))[2].find(w("p")), "Template drafted from the repository records (issue #115)",
  "Template drafted from the project's records")
d.insert_row_after(rows[1], ["0.2", "2026-12-18", "Review comments from J. Bal, M. Madsen and J. Han; suggested "
                             "changes and replies (tracked, by Claude)", "J. Bal, M. Madsen, J. Han; Claude Code",
                             "Not approved"])

# --------------------------------------------------------------------------
# Appendix A
# --------------------------------------------------------------------------
for req, old, new in [("Secure accelerometer slack", "9.4", "9.4, 9.5"),
                      ("Eye protection", "6.2", "6.2, 6.5"),
                      ("A preventive step for each previous incident", "17.3", "17.3, Appendix E"),
                      ("Rebound and secondary impacts", "12.2", "12.2"),
                      ("Pre-drop checklist and communication", "1.2, 12.1", "1.2, 1.3, 12.1, 12.4")]:
    tr = d.row_of(P(req, exact=True))
    if old != new:
        R(tr.findall(w("tc"))[1].find(w("p")), old, new)

# --------------------------------------------------------------------------
# Appendix B
# --------------------------------------------------------------------------
p = P("ID (plus previous)")
R(p, "Drop ID (plus previous)", "Session ID (TP4 session name), previous session ID, and date")
d.reply(453, "Kept your idea of an ID linking this sheet to the summary table, renamed \"session ID\" because it "
        "identifies a session rather than one drop. The TP4 session name can serve as it, since it is already unique. "
        "I put the date back on the sheet, because the date is the first thing anyone looks up later.")
p = P("Operators (and handovers)")
R(p, "Operators (and handovers)", "Operators: release controller and spotter (and handovers)")
p = P("Release controller (and handovers)")
d.delete_row(d.row_of(p))
d.reply(458, "Deleted. The operators row above now names the release controller and the spotter.")
p = P("Configuration: height, mass, absorber, bungee cords, pressure")
R(p, "Configuration:", "Setup type (5.3) and configuration:")
p = P("Start and end times")
d.insert_row_after(d.row_of(p), ["Fragmentation risk (6.5): yes or no; eye and hearing protection", None])
d.insert_row_after(d.row_of(p), ["Test drop (12.4): time, checked by", None])
p = P("End-of-session gauge reading")
d.insert_row_after(d.row_of(p), ["Stops, failed releases and interrupted tests: time, what happened, what fixed it",
                                 None])
p = P("Drop ID")
R(p, "Drop ID", "Session ID")
d.reply(460, "Same as above: \"session ID\". With the date column, this table works as the running summary across "
        "sessions, as you intended.")

# --------------------------------------------------------------------------
# Appendix C
# --------------------------------------------------------------------------
p = P("Type (anomaly, error, damage, near miss, safety incident)")
R(p, "Type (anomaly, error, damage, near miss, safety incident)", "Type (check all that apply)")
R(cell_p(d.row_of(p), 1), "", "") if False else None
ent = d.row_of(p).findall(w("tc"))[1].find(w("p"))
ent.append(d._ins_with(d.runs_from_spec("☐ Anomaly   ☐ Error   ☐ Equipment damage   ☐ Near miss   ☐ Injury or "
                                        "safety incident")))
d.reply(1001138922, "Done: five check boxes in the entry column.")
p = P("Corrective action", exact=True)
R(p, "Corrective action", "Corrective action (the fix that stops it happening again, and any change to this SOP, "
  "with its section)")
p = P("Preventive step added to this SOP (section)")
d.delete_row(d.row_of(p))
d.reply(446564112, "They are different: \"immediate action\" is what you did on the spot to make it safe (stopped "
        "the run, secured the tower), and \"corrective action\" is the fix that stops it happening again (replaced "
        "the cable, added strain relief). I kept both, and merged \"Corrective action\" with the \"Preventive step "
        "added to this SOP\" row, which was the real duplicate.")

# --------------------------------------------------------------------------
# Appendix D (sources) -> deleted; new appendices D to G
# --------------------------------------------------------------------------
hD = P("Appendix D. Source records")
srcs = [hD]
nx = hD.getnext()
while nx is not None and nx.tag == w("p"):
    srcs.append(nx)
    nx = nx.getnext()
last_src = srcs[-1]
for p_ in srcs:
    d.delete_paragraph(p_)
d.reply(465, "Deleted, as you suggested. Nothing in the document links to the repository any more.")

p = P("Figure 6. Drop block during the first drop tests.")
R(p, "Photo: issue #36 (copy).", "Photo: from the video of the first drop test, 2026-05-20.")

# Restart the numbered lists in 6.3 and 7.1 (they continued the numbering of earlier sections)
def _pstyle(p_):
    ps = p_.find(w("pPr") + "/" + w("pStyle"))
    return ps.get(w("val")) if ps is not None else None


for first, count in (("Exclusion zone: at least 1 m", 4),
                     ("Pull the safety keys out of the safety box (Figure 5 (b))", 4)):
    n_ = d.new_num()
    p_ = P(first)
    k_ = 0
    while k_ < count and p_ is not None:
        if p_.tag == w("p") and ptext(p_).strip() and _pstyle(p_) == "ListNumber":
            d.restyle(p_, "ListNumber", num_id=n_)
            k_ += 1
        p_ = p_.getnext()
    assert k_ == count, first

toc_h = None
for p_ in d.paragraphs():
    if ptext(p_).strip() in ("Contents", "Table of contents", "Table of Contents"):
        toc_h = p_
        break
if toc_h is not None:
    d.comment_para(toc_h, "The table of contents still shows the old headings. After accepting the changes, "
                   "right-click it and choose Update Field, then Update entire table.")
else:
    print("WARNING: no table of contents heading found")

exec(open("/tmp/sop-tools/plan_appendices.py").read())

# footer: revision line
_fp = [x for x in d.trees["footer1"].getroot().iter(w("p")) if "Revision 0.1 (template), 2026-10-29" in ptext(x)]
assert len(_fp) == 1, len(_fp)
R(_fp[0], "Revision 0.1 (template), 2026-10-29", "Revision 0.2 (draft), 2026-12-18")

d.save()
import json as _json
_json.dump(_R_LOG, open("/tmp/sop-tools/rlog.json", "w"))
print("comments added:", len(d.comment_log), "replacements:", len(_R_LOG))
