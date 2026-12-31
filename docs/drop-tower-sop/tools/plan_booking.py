"""Booking by time slot (issue #115, Jinkwan Han, 2026-12-19).

The drop tower used to be booked for whole days. It is now booked by time
slot, so several people can use it on the same day, and a whole day can still
be booked. This rewrites "Booking the drop tower" in section 4 as tracked
changes by "Claude", changes the two other places that assumed whole-day
booking (checklist 1.1 and the sensor handling step in 9.3), adds a line to
the revision history, and leaves one comment with the questions to settle.

Usage: python plan_booking.py <unpacked-docx-dir>
Run it on the unpacked rev 0.2 review copy (drop-tower-sop-rev0.2-review.docx
at commit 1521c6e). Every edit is located by its text and fails loudly if the
text is not found, so it cannot apply twice.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tc import TrackDoc, ptext  # noqa: E402

d = TrackDoc(sys.argv[1], author="Claude", initials="CL", date="2026-12-19T21:30:00Z")
P = d.P

# --------------------------------------------------------------------------
# Section 4, "Booking the drop tower"
# --------------------------------------------------------------------------
label = P("Booking the drop tower", exact=True)

p2 = P("Plan the tests for the day you want.")
d.replace(p2, "the tests for the day you want.",
          "your tests, then book a time slot long enough for setup, testing and putting everything away. Put "
          "your name in the booking.")

p3 = P("Book the drop tower for the whole day if you will be using it throughout the day")
d.replace(p3, "Book the drop tower for the whole day if you will be using it throughout the day, or a smaller "
              "time slot. You may book several days in a row if using specific time slots, but not whole days.",
          "Several people can use the drop tower on the same day, so book only the time you need. If you need "
          "the tower all day, for example for a long automatic run, you can still book the whole day.")
d.add_paragraphs_after(p3, [
    dict(spec="You may book time slots on several days in a row, but not several whole days in a row.", like=p3),
])

p4 = P("If someone has already booked the date you need")
d.replace(p4, "the date you need", "the time you need")
d.add_paragraphs_after(p4, [
    dict(spec="Finish within your time slot: put the setup away and complete checklist 1.4 before it ends, so "
              "the next person finds the tower clear and in the secure state. If you need more time, extend "
              "your booking if the calendar is free, or ask the person booked after you.", like=p4),
    dict(spec="If your plans change or you finish early, change or delete your booking so others can use the "
              "time.", like=p4),
])

d.comment_para(label, (
    "Rewritten for booking by time slot, as Jinkwan asked on 2026-12-19: several people can now use the tower "
    "on the same day, and a whole day can still be booked. Checklist 1.1 and section 9.3 (sensors go back in "
    "their cases at the end of each session, not the end of the day) are changed to match.\n"
    "Please check:\n"
    "1. Is the rule on several days in a row still right (time slots yes, whole days no)?\n"
    "2. Items 6 and 7 are new: finish and put everything away within your slot, and change or delete a booking "
    "you no longer need. Keep or delete them.\n"
    "3. If the lab sets a shortest or longest slot, or how far ahead people may book, add it here."))

# --------------------------------------------------------------------------
# Checklist 1.1: the booking line assumed one team per day
# --------------------------------------------------------------------------
c11 = P("The drop tower is booked for today on the Smash Lab calendar")
d.replace(c11, "booked for today on the Smash Lab calendar, and any shared day is coordinated with the other "
               "booking.",
          "booked on the Smash Lab calendar for this session, with time to set up and put everything away.")

# --------------------------------------------------------------------------
# 9.3: sensors went back in their cases at the end of the day
# --------------------------------------------------------------------------
s93 = P("Carry sensors in their cases. At the end of the day")
d.replace(s93, "At the end of the day", "At the end of each session")

# --------------------------------------------------------------------------
# 19: revision history
# --------------------------------------------------------------------------
r02 = d.row_of(P("Review comments from J. Bal, M. Madsen and J. Han; suggested changes"))
d.insert_row_after(r02, [
    "0.2", "2026-12-19",
    "Section 4: the drop tower is booked by time slot, so several people can use it on the same day. A whole "
    "day can still be booked. Checklist 1.1 and section 9.3 changed to match (tracked, by Claude).",
    "J. Han; Claude Code", "Not approved"])

d.save()

for p in (p2, p3, p4, c11, s93):
    print("OK:", ptext(p))
print("comments added:", [c for c, _, _ in d.comment_log])
