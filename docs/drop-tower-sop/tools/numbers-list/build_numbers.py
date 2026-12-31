"""Build 'Drop Tower SOP: numbers and locations to check' (docx) from the placeholder
list and a curated list of existing values. Usage: python build_numbers.py <items.json> <clean.pdf> <out.docx>"""
import json, re, sys
import pymupdf
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

items_path, pdf_path, out = sys.argv[1:4]
items = json.load(open(items_path))
pages = [re.sub(r"\s+", "", p.get_text()) for p in pymupdf.open(pdf_path)]
N = lambda s: re.sub(r"\s+", "", s)


def page_of(needle, start=3):
    for i in range(start - 1, len(pages)):
        if N(needle) in pages[i]:
            return i + 1
    for i in range(len(pages)):
        if N(needle) in pages[i]:
            return i + 1
    return None


# fix pages: front matter is page 1; otherwise fall back to the previous item's page
prev = 1
for it in items:
    if not it["section"]:
        it["section"] = "Front page"
        it["page"] = 1
    if it["page"] is None:
        it["page"] = prev
    prev = it["page"]

# ---------------------------------------------------------------- existing values
EXISTING = [
    ("5.1", "Model and serial number", "Maximum acceleration 5,000 g; minimum pulse duration 0.25 ms (half-sine)",
     "M23 manual (USB stick) or Jeff Hill"),
    ("5.1", "Maximum velocity change", "Maximum velocity change 24 to 32 ft/s (7.3 to 9.7 m/s)",
     "M23 manual or Jeff Hill (it depends on the configuration)"),
    ("5.1", "Maximum payload", "Maximum payload 80 lb (36 kg); table 9.06 in by 9.06 in",
     "M23 manual; measure the table"),
    ("5.1", "Plant air at 90 psi", "Air supply 90 psi (6.2 bar)", "M23 manual; read the regulator in the lab"),
    ("5.1", "200 to 240 VAC three-phase", "Machine power 200 to 240 VAC or 380 to 480 VAC three-phase",
     "Nameplate on the machine, or Jeff Hill"),
    ("10. Pre-test inspection", "between 80 and 120 psi", "Air pressure 80 to 120 psi (5.5 to 8.3 bar) in the "
     "pre-test inspection, against 90 psi on the data sheet", "M23 manual; regulator setting in the lab"),
    ("3. Definitions and roles", "about 1 in above the bottom", "Rest position about 1 in above the bottom",
     "Measure in the lab"),
    ("8. Approved operating limits", "About 77 in free fall", "Maximum drop height about 77 in free fall with the "
     "bungee cords removed", "Measure, or the M23 manual"),
    ("8. Approved operating limits", "About 42 s per drop", "About 42 s per drop in section 8, but about 40 s per "
     "drop in 12.1", "Time one automatic run and use one value in both places"),
    ("6.3 Ejected parts and personnel clearance", "at least 1 m (about 3 ft)", "Exclusion zone at least 1 m "
     "(about 3 ft) around the tower", "Measure the taped zone on the floor"),
    ("7.2 Supporting the raised mass", "Klein 601-6 screwdrivers, 3/16 in", "Safety keys: Klein 601-6 "
     "screwdrivers, 3/16 in shank (the replacement is a 601-10)", "Measure the shanks with calipers"),
    ("9.2 Using proper shock accelerometers", "10 V / 1.059 mV/G", "TP4 full scale 10 V / 1.059 mV/G = "
     "9,442.9 G for CH5 (10 V checked in the TP4 User's Guide, p. 23)", "Sensor data sheets for the sensor's own "
     "range, which can be lower"),
    ("9.2 Using proper shock accelerometers", "0.690", "Sensitivities: Dytran 3133A4 X 0.690, Y 0.667, "
     "Z 0.734 mV/G; PCB 350C04 1.059 mV/G", "Calibration certificates"),
    ("Appendix F. Channel and sensor settings from past experiments", "100 ms record at a 1.25 MHz",
     "TP4 settings: 100 ms at 1.25 MHz, 2 % pre-trigger, trigger on CH5 at 150 G", "TP4 settings screen "
     "(Figure F1)"),
    ("Appendix G. Safety key holder", "160 mm (6.5 in)", "Key holder needs about 160 mm (6.5 in) clear under the "
     "shelf", "Measure the shanks and the mounting spot"),
]

NUMBER_HINT = re.compile(r"\d|___|\[N\]|%|psi|mass|torque|interval|how many|maximum drops|margin|serial|"
                         r"\[number\]|\[ \]|\[10 s\]|\[5 s\]|\[1\.5\]|\[two people\]|by more than|level once",
                         re.I)


def is_number(it):
    if it["placeholder"] == "[ ]":
        return True
    ph = re.sub(r"(Figure|section|sections|Appendix|step)\s+[\dA-G]+(\.\d+)?( \(\w\))?", "", it["placeholder"],
                flags=re.I)
    return bool(NUMBER_HINT.search(ph))


def number_source(it):
    s = (it["placeholder"] + " " + it["row"] + " " + it["context"]).lower()
    ph = it["placeholder"].lower()
    if any(k in ph for k in ("[n]", "%", "[1.5]", "[10 s]", "[5 s]", "[two people]", "how many", "maximum drops")):
        return "Team decision, approved by Jeff Hill"
    if "mass" in s or "height:" in s or "sound level" in s or "level once" in s or "by more than" in ph:
        return "Measure in the lab"
    if any(k in s for k in ("torque", "bend radius", "cable data sheet", "350c04", "73149", "dytran",
                            "ch2", "ch3", "ch4", "ch5", "calibrat", "range", "shock survival")):
        return "Sensor data sheet or calibration certificate"
    if "serial" in s or "[number]" in ph:
        return "Read it off the machine or the recorder"
    if any(k in s for k in ("psi", "air", "brake", "pad wear", "lubricant", "drop height", "peak table",
                            "drop mass")):
        return "M23 manual (USB stick), Lansmont, or Jeff Hill"
    return "Team"


def other_owner(it):
    s = (it["placeholder"] + " " + it["row"] + " " + it["context"]).lower()
    ph = it["placeholder"].lower()
    if any(k in ph for k in ("photo", "replace figure", "replace (a)", "replace with a labeled")):
        return "Team: take the photo"
    if any(k in s for k in ("emergency stop", "control box", "power key", "rest position", "lowers it",
                            "screens", "[stop", "reset", "release control", "what it does", "hazards left",
                            "setting name", "other causes", "message", "mid-drop", "the post on the block",
                            "controller")):
        return "Jeff Hill, or the M23 manual"
    if any(k in ph for k in ("location", "drawer", "valve", "disconnect", "where it sits", "confirm, and list")):
        return "Check in the lab (CB 152A)"
    if any(k in s for k in ("supervisor", "phone", "document number", "approved by", "next review", "byu",
                            "training", "trainer", "restart condition", "halted", "thayne")):
        return "Thayne Wagner, Jeff Hill or BYU safety office"
    return "Team"


num_items = [it for it in items if is_number(it)]
other_items = [it for it in items if not is_number(it) and it["placeholder"] != "[gray brackets]"]

# ---------------------------------------------------------------- document
doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(1.8)
sec.top_margin = sec.bottom_margin = Cm(1.6)
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10)


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), fill)
    tcPr.append(sh)


def table(headers, rows, widths):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(9)
        shade(c, "D9E2F3")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(v))
            r.font.size = Pt(9)
    t.autofit = False
    for i, wd in enumerate(widths):
        t.columns[i].width = Cm(wd)
    for row in t.rows:
        for i, wd in enumerate(widths):
            row.cells[i].width = Cm(wd)
    # repeat the header row on each page
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    return t


def trim_label(s, n=70):
    s = s.strip()
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0]
    return cut + "..."


def trim_pre(s, n=50):
    s = s.strip()
    if len(s) <= n:
        return s
    tail = s[-n:]
    tail = tail.split(" ", 1)[1] if " " in tail else tail
    return "..." + tail


def short_section(s):
    m = re.match(r"^(\d+(\.\d+)?)\.?\s", s)
    if m:
        return m.group(1)
    m = re.match(r"^(Appendix [A-G])", s)
    return m.group(1) if m else s


doc.add_heading("Drop Tower SOP: numbers and locations to check", level=1)
p = doc.add_paragraph()
p.add_run("For revision 0.2 of the drop tower SOP (2026-12-18), issue #115. ").bold = True
p.add_run("Page numbers are those of the all-changes-accepted preview PDF "
          "(drop-tower-sop-rev0.2-changes-accepted-preview.pdf, 36 pages). In Word the pages can shift by one or "
          "two, so each entry also gives the section, and the bracketed text can be found with Find. "
          "Table 1 lists values already in the SOP that should be double-checked against the machine, a "
          "measurement or a manual. Table 2 lists numbers that are still blank. Table 3 lists the other blanks "
          "(locations, descriptions, photos and names), with who is most likely to know.")
p = doc.add_paragraph()
p.add_run("Where to look: ").bold = True
p.add_run("the M23 and TP4 manuals are on the USB stick in the drawer under the Smash Lab computer (section 5.1). "
          "Jeff Hill can answer most questions about the machine and the control box (sections 5.1, 8 and 14).")

doc.add_heading("Table 1. Values in the SOP to double-check", level=2)
rows = []
for sec_name, needle, what, src in EXISTING:
    rows.append([page_of(needle) or "", short_section(sec_name), what, src])
rows.sort(key=lambda r: (r[0] if isinstance(r[0], int) else 999))
table(["Page", "Section", "Value", "Check against"], rows, [1.5, 2.2, 8.2, 5.5])

doc.add_heading("Table 2. Numbers still blank", level=2)
rows = []
for it in num_items:
    where = short_section(it["section"])
    what = it["placeholder"]
    if it["row"] and it["row"] not in ("☐",):
        what = f'{trim_label(it["row"])}: {what}'
    elif it["pre_disp"]:
        what = f'{it["pre_disp"]} {what}'
    rows.append([it["page"], where, what, number_source(it)])
table(["Page", "Section", "Blank (with the text just before it)", "Who or what can answer"], rows,
      [1.5, 2.2, 8.2, 5.5])

doc.add_heading("Table 3. Other blanks: locations, descriptions, photos and names", level=2)
order = ["Jeff Hill, or the M23 manual", "Check in the lab (CB 152A)", "Thayne Wagner, Jeff Hill or BYU safety office",
         "Team: take the photo", "Team"]
for owner in order:
    sel = [it for it in other_items if other_owner(it) == owner]
    if not sel:
        continue
    doc.add_paragraph().add_run(f"{owner} ({len(sel)})").bold = True
    rows = []
    for it in sel:
        what = it["placeholder"]
        if it["row"] and it["row"] not in ("☐",):
            what = f'{trim_label(it["row"])}: {what}'
        elif it["pre_disp"]:
            what = f'{it["pre_disp"]} {what}'
        rows.append([it["page"], short_section(it["section"]), what])
    table(["Page", "Section", "Blank (with the text just before it)"], rows, [1.5, 2.2, 13.7])

doc.add_paragraph()
doc.add_paragraph("Compiled by Claude from the revision 0.2 review copy, 2026-12-18. Counts: "
                  f"{len(EXISTING)} values to double-check, {len(num_items)} blank numbers, "
                  f"{len(other_items)} other blanks.")
doc.save(out)
print("existing", len(EXISTING), "numbers", len(num_items), "other", len(other_items))
missing = [e for e in EXISTING if page_of(e[1]) is None]
print("existing values not found in PDF:", [m[1] for m in missing])
