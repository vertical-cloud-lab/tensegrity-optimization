# Executed inside plan.py (shares its namespace: d, P, R, L, lbl, body, last_src, tbl52_copy, fig8_*).
import os as _os

like_tbl = d.table_of(P("Meaning in this SOP"))
cur = last_src


def _after(cur, items):
    new = d.add_paragraphs_after(cur, items)
    return new[-1]


# ---------------- Appendix D. Troubleshooting ----------------
cur = _after(cur, [dict(spec="Appendix D. Troubleshooting", style="Heading1"),
                   body("Put the tower in the secure state (section 3) before reaching into it to find a fault. If "
                        "a problem is not listed here, or the fix does not work, stop and ask the supervisor. Add "
                        "new problems to this table when they are solved.")])
rows_D = [
    ["Missing impacts, steps in the baseline, false triggers, or a channel that drops in and out",
     "Damaged sensor or cable, or a loose connection",
     "Stop. Check the sensor mounting, the cable along its whole length, and both connectors. Reseat the "
     "connectors; swap the cable if the fault stays. Repeat the test drop.", "9.3 to 9.5"],
    ["A channel shows nothing after its sensor was unplugged and plugged back in",
     "The channel was not re-enabled", "Re-enable the channel in the TP4 and check that it is active before the "
     "next drop.", "11"],
    ["Small drops do not trigger, or the TP4 captures while the drop block is being raised",
     "Trigger level too high (missed drops) or too low (lifting noise)",
     "Set the level between the lifting noise and the smallest real impact. A 500 G level missed 5 in drops "
     "before.", "11"],
    ["A channel at full scale (clipped), or the TP4 overloads and stops recording during a run",
     "Sensor or channel range too low for the peak. A channel over its range can stop the TP4.",
     "Use a higher-range sensor or a lower drop, and turn off channels with no sensor attached. An overload once "
     "stopped a 500-drop run at drop 256.", "9.2, 11"],
    ["TP4 settings changed or blank", "Settings were reset", "Re-enter them from the session log or Appendix F, "
     "and photograph the screen.", "11"],
    ["The release hook stays open after a drop, so the drop block is not picked up",
     "Dirt or old lubricant on the hook pivot. WD-40 alone did not fix it; lubricating it a second time did.",
     "With power and air off and the drop block at its rest position, swing the hook by hand: it should fall "
     "closed from any angle. Clean the hook, its pivot and the faces it touches with isopropyl alcohol, then "
     "lubricate the pivot only [lubricant: confirm] and keep oil off the flat faces. If it still sticks, tell the "
     "supervisor. Until then it may be flipped closed by hand when nothing is under the drop block (9.1).",
     "9.1, 14"],
    ["The tower raises or releases with a safety key out of the safety box",
     "A setting in the control box is wrong",
     "Stop, tag the control box \"Do not operate\" and notify the supervisor. This was fixed before by setting up "
     "the emergency stop in the control box settings: [menu and setting name].", "7.1"],
    ["The control box will not raise or release, or shows a message",
     "A safety key is out of the safety box [other causes]",
     "Put both keys back in the box and clear the message [how]. If it stays, put the tower in the secure state "
     "and ask the supervisor.", "7.1"],
    ["The drop block hits slower than expected (below free-fall speed), or feels rough when raised",
     "Dirty or dry guide rods", "Clean and grease the guide rods [lubricant and interval: confirm]. This once "
     "fixed a drop block that reached only 79 to 86 % of free-fall speed.", "10"],
    ["The absorber lifts with the drop block, or ends up out of place",
     "Polyurethane sheet sticking to the drop block",
     "Coat the top of the sheet with felt fibers by pressing a felt sheet onto it, or dust it with talc. Check "
     "that the mat is in place before the next drop.", "9.1"],
    ["A second impact, or the drop block creeps down after it is caught",
     "Brakes not catching: low air pressure, or worn brakes",
     "Stop. Check the air pressure (section 10) and ask the supervisor to check the brakes.", "12.2"],
    ["A sensor came loose or fell off", "Mounting not secure, or a pull on its cable",
     "Stop. Re-mount it in the housing with the cable wrapped (9.5) and do a tug test. If it hit anything, check "
     "its sensitivity before using it again.", "9.3, 9.5"],
]
tD = d.make_table(["Symptom", "Likely cause", "What to do", "Section"], rows_D, [2200, 2200, 3960, 1000],
                  like_tbl=like_tbl, size=18)
cur = d.insert_table_after(cur, tD)

# ---------------- Appendix E. Maintenance and incident record ----------------
cur = _after(cur, [dict(spec="Appendix E. Maintenance and incident record", style="Heading1"),
                   body("Record every incident, repair and maintenance task here: the date, what happened or what "
                        "was done, who did it, and the follow-up, with the section of this SOP that prevents a "
                        "repeat. Use Appendix C as well for incidents. Print more copies of the blank rows as "
                        "needed. The first rows are past events, with the preventive step for each."),
                   dict(spec="E.1 Maintenance and incidents", style="SOPLabel")])
rows_E = [
    ["2026-05-26", "With bungee cords pulling the drop block faster than free fall, an untied specimen lifted off "
     "the base and landed out of line. The cage top plate could tilt about 25°.", "",
     "Specimens tied to the base plate; bungee cords only in approved setups (5.3, 8)."],
    ["June 2026", "Default sensitivities typed into the TP4 instead of certificate values. A channel saturated, the "
     "TP4 captured while the drop block was raised, and 5 in drops did not trigger.", "",
     "Sensitivities from calibration certificates; trigger level between lifting noise and the smallest impact "
     "(11)."],
    ["2026-06-23 to 2026-07-06", "Accelerometers fell off or came loose five times: not fully secured, press fit "
     "alone, seated halfway, wax alone on the base plate, and an oversized key seat.", "",
     "Key seat deepened to 6.1 mm, wax inside the housing, tape over the entrance, cable tied to a rod, base "
     "sensor taped; tug test and checks before the test drop (9.3 to 9.5)."],
    ["2026-07-13 and 2026-07-15", "Low-range channels over full scale at 10 in. One overloaded the TP4 and "
     "stopped a 500-drop run at drop 256.", "", "Sensors chosen for the expected peak; unused channels off (9.2, "
     "11)."],
    ["2026-07-22", "Release hook stuck open after more than 1,500 drops. WD-40 did not fix it; lubricating it a "
     "second time did.", "", "Hook check before every raise (9.1); hook procedure (Appendix D)."],
    ["2026-07-29", "A session's data were lost: channels were not re-enabled after the sensors were reconnected.",
     "", "Re-enable and check channels after any reconnection (11)."],
    ["2026-07-30", "A safety key left in a guide rod after a mat change snapped when the drop block was dropped "
     "onto it. Key replaced.", "", "Keys counted back into the safety box before running (7.2)."],
    ["2026-08-04 to 2026-08-05", "A second safety key broke, and the tower was found to run with its keys out of "
     "the safety box. Control box tagged \"Do not operate\" until the control box setting was corrected on "
     "2026-08-05.", "", "Interlock check at the start of every session (7.1)."],
    ["2026-08-10", "Guide rods cleaned and greased after the drop block reached only 79 to 86 % of free-fall "
     "speed.", "", "Guide rods in the pre-test inspection (10)."],
    ["2026-08-18", "TP4 settings were cleared and re-entered (Appendix F).", "", "Settings compared with the "
     "reference each session (11)."],
    ["2026-10-17 to 2026-10-19", "CH5 accelerometer cable intermittent for an hour, then broke at the connector. "
     "Drop tower use halted.", "", "Cable strain relief at both ends, slow-raise check, cable inspection, stop on "
     "missing impacts (9.4, 9.5)."],
] + [["", "", "", ""] for _ in range(6)]
tE = d.make_table(["Date", "What happened or what was done", "By", "Follow-up and preventive step (section)"],
                  rows_E, [1500, 4060, 1000, 2800], like_tbl=like_tbl, size=18)
cur = d.insert_table_after(cur, tE)
cur = _after(cur, [dict(spec="E.2 Sensor calibration record", style="SOPLabel"),
                   body("Record each calibration and the sensitivity on the certificate, and enter that sensitivity "
                        "in the TP4 (11).")])
rows_cal = [
    ["Dytran 3133A4 tri-axis", "11799", "2023-04-20", "[ ]", "X 0.690, Y 0.667, Z 0.734 mV/G", ""],
    ["PCB 350C04 single-axis [confirm]", "73149 [confirm]", "2022 (sticker)", "[ ]", "1.059 mV/G",
     "Cable broke at the connector, 2026-10-19"],
] + [["", "", "", "", "", ""] for _ in range(4)]
tC = d.make_table(["Sensor", "Serial", "Calibrated", "Next due", "Certificate sensitivity", "Notes"], rows_cal,
                  [2000, 1100, 1300, 1100, 2000, 1860], like_tbl=like_tbl, size=18)
cur = d.insert_table_after(cur, tC)

# ---------------- Appendix F. Past settings ----------------
cur = _after(cur, [dict(spec="Appendix F. Channel and sensor settings from past experiments", style="Heading1"),
                   body("Each entry records one experiment's settings and why they were chosen, so the next "
                        "experiment can start from settings that worked. Add an entry for each new experiment: the "
                        "dates, the operators, the scope, the channel table, the TP4 settings and the reasons."),
                   dict(spec="F.1 Tensegrity drop tests, June to October 2026", style="SOPLabel"),
                   body("Scope: tensegrity specimens tied to an acrylic base plate on the drop block, dropped from "
                        "5 to 60 in onto felt, cardboard or polyurethane absorbers. The tri-axis sensor measured "
                        "the response at the top vertex, and the single-axis sensor measured the input at the base "
                        "plate. Operators: [names]."),
                   ])
cur.addnext(tbl52_copy)
cur = tbl52_copy
cur = _after(cur, [
    body("TP4 settings: 100 ms record at a 1.25 MHz sample rate, 2 % pre-trigger, ICP on for CH2 to CH5, trigger on "
         "CH5 at 150 G (Figure F1)."),
    body("Why: the base-plate sensor (CH5) sees every impact, so it triggers the capture. Trigger levels from 150 G "
         "to 1,000 G were tried: 500 G missed the 5 in drops, and a level that is too low captures noise from "
         "raising the drop block. [Why 1.25 MHz and 100 ms: add the reasoning.]"),
    body("Rebound: in two 60 in drops onto five felt sheets filmed at 960 frames per second, the drop block bounced "
         "back at 0.35 to 0.43 times its impact speed, and the brakes stopped it 86 to 89 ms after impact, 130 to "
         "150 mm above the absorber, with no second impact (section 12.2, Figure 9)."),
])
cur.addnext(fig8_img_copy)
fig8_img_copy.addnext(fig8_cap_copy)
cur = fig8_cap_copy
R(fig8_cap_copy, "Figure 8.", "Figure F1.")
R(fig8_cap_copy, "Photo: calibration-check record, PR #86.", "Photo: calibration-check record, 2026-08-18.")

# ---------------- Appendix G. Safety key holder ----------------
cur = _after(cur, [dict(spec="Appendix G. Safety key holder", style="Heading1"),
                   body(RS.HOLDER_BODY if hasattr(RS, "HOLDER_BODY") else
                        "[Safety key holder: description and photo.]")])
if getattr(RS, "HOLDER_IMG", None) and _os.path.exists(RS.HOLDER_IMG):
    rid = d.add_image(RS.HOLDER_IMG, "image11.jpg")
    src_img_run = [r for r in fig9_img.iter(w("r")) if r.find(w("drawing")) is not None][0]
    emu_w = int(2.0 * 914400)
    emu_h = int(emu_w * 1238 / 652)
    img_run = d.drawing_run_like(src_img_run, rid=rid, cx=emu_w, cy=emu_h)
    img_p = d.new_paragraph(None, like=fig9_img)
    ins = d.make_ins()
    ins.append(img_run)
    img_p.append(ins)
    cur.addnext(img_p)
    cur = img_p
    cur = _after(cur, [dict(spec=RS.HOLDER_CAPTION, style="Caption")])
