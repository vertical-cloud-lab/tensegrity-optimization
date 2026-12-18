"""Text that depends on the source search (agent report, 2026-12-18)."""

BASE_TERM = "seismic base"
CARRIAGE_TERM = "carriage"

LIFT_DEF = ("The chain hoist at the top of the frame. A crosshead on the chain carries the release hook: it is "
            "lowered onto the drop block, the hook closes onto the post on the drop block, and the hoist raises "
            "both to the drop height. The SOP request calls it the pulley.")
LIFT_ROW = "Hoist (pulley) and its chain"

LOWER_HOW = "[which control lowers it]"

STOP_HOW = ("with [STOP; confirm the wording] on the control box (pulling a safety key out of the safety box also "
            "stops the tower, but do not do that while the drop block is falling [check in the manual what it "
            "does mid-drop])")

STOP_REPLY = ("Filled in with your description: press the stop button on the control box, with a placeholder for "
              "its exact wording. None of the photos in the records show the control box screen during a run, "
              "so I couldn't read it. I also added your note that pulling a safety key stops the tower too, but not "
              "while the drop block is falling, until the manual says what it does mid-drop. The TP4 software has "
              "its own Cancel button (TP4 User's Guide), but that stops the recorder, not the tower.")

KEYS_OUT_REPLY = ("I could not find a photo or video of the control box screen with a key out: every photo of the "
                  "console in the records shows the screen off. I wrote the check the way you describe it (the box "
                  "shows a message until the key is back in, then the message is cleared), with placeholders for "
                  "the wording and how to clear it. A photo of the screen with a key out would be worth adding. The "
                  "training videos might show it, but I couldn't open YouTube from here.")

HOIST_REPLY = ("\"Hoist\" is the chain lift at the top of the frame that raises the drop block. A crosshead on its "
               "chain carries the release hook: it is lowered onto the drop block, the hook closes onto the post on "
               "the drop block, and the hoist raises both to the drop height. The SOP request calls it the pulley. "
               "Section 3 now defines it that way. This step now says to lower the drop block with the control box; "
               "which control does that is a placeholder.")

CALENDAR_REPLY = ("I could not find the calendar's own link anywhere: not in the repository, and not in the issue "
                  "and PR threads. The Slack message is the only link on record. Please paste the calendar link "
                  "into this hyperlink, or reply with it and it can go in next round.")

FULLSCALE_REPLY = ("I checked it against the TP4 User's Guide (p. 23): Full Scale is \"calculated based upon a full "
                   "scale output of 10 volts from the signal conditioner\", and it can be set to 5 V or 2.5 V "
                   "instead. All four channels on the settings screen match 10 V divided by the sensitivity to the "
                   "last digit (for example 10 V / 0.690 mV/G = 14,493 G for CH2). So the arithmetic is right. What "
                   "still needs checking is each sensor's own measurement range and shock survival on its data "
                   "sheet, since those can be lower. I added a sentence saying so. Jinkwan or Dr. Hill can confirm.")

DUST_TEXT = ("this can be fixed by pressing a felt sheet against the top of the sheet a few times so a layer of "
             "felt fibers sticks to it (this worked before), or by dusting it with talc.")

TERMS_REPLY = ("The M23 data sheet and brochure don't name either part, so I used the general shock-machine terms. "
               "The stationary block at the bottom that the drop block strikes is the \"seismic base\"; I replaced "
               "\"center block\" with it and added it to the definitions. For the moving block I kept \"drop "
               "block\": the whole document and the team use it, and section 3 now notes that shock machines in "
               "general call it the carriage. If the M23 manual on the USB stick uses other names, a find and "
               "replace will do it.")

ONSHAPE_URL = ("https://cad.onshape.com/documents/df77e738b58c301f1958937c/w/c3afa460597a893235ab4ce3/e/"
               "b7e49b536115228b596fa64f")

KEY_HOLDER_REPLY = ("Done. The keys are Klein 601-6 screwdrivers (3/16 in round shank), and the replacement is a "
                    "601-10 with the same shank, both with the tips cut off. I made a wall or bench-edge rack where "
                    "both keys hang shank-down through two numbered holes with their handles resting on top, so it "
                    "takes any shank length and you can see at a glance that both keys are there. It is in Onshape "
                    "as \"Drop tower safety key holder\" in the Vertical Cloud Lab company (link in Appendix G), "
                    "with STEP and STL files and the script that generates it in the repository. Appendix G "
                    "describes it. Please fill in where it goes.")

HOLDER_BODY = ("Both safety keys hang in this rack, outside the safety box, whenever the tower is in the secure "
               "state (checklist 1.4). The keys hang shank-down through the two numbered holes with their handles "
               "resting on the shelf, so the rack takes either key (Klein 601-6 or 601-10, 3/16 in shank, tips cut "
               "off) whatever its shank length, and an empty hole shows at a glance that a key is missing. Size: "
               "120 mm wide, 50 mm deep and 70 mm tall. It needs about 160 mm (6.5 in) of clear space under the "
               "shelf for the shanks. Mount it with two #8 or M4 countersunk screws through the back plate at "
               "[location: near the safety box, on the wall or the bench edge]. Print it upside down (top of the "
               "shelf on the bed) in PLA or PETG with a 0.6 mm nozzle, 4 walls and 30 % infill. CAD: Onshape "
               "document \"Drop tower safety key holder\" in the Vertical Cloud Lab company "
               "(cad.onshape.com/documents/df77e738b58c301f1958937c), and STEP and STL files in the project "
               "repository.")
HOLDER_IMG = "/tmp/keyholder/render-with-keys.jpg"
HOLDER_CAPTION = ("Figure G1. Safety key holder with both keys in it (rendering; the keys are simplified). The holes "
                  "are numbered 1 and 2, and \"SAFETY KEYS\" is engraved on the front edge. Rendering: Claude, "
                  "2026-12-18.")
