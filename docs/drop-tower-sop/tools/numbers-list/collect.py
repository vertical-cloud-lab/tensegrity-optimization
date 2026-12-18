"""Collect every [bracketed] placeholder in the accepted document with its section,
row label and page in the rendered PDF. Usage: python collect.py <accepted-dir> <clean.pdf> <out.json>"""
import json, re, sys
sys.path.insert(0, "/tmp/sop-tools")
from lxml import etree
import pymupdf
from tc import w, ptext

acc, pdf, out = sys.argv[1:4]
root = etree.parse(f"{acc}/word/document.xml").getroot()
body = root.find(w("body"))
N = lambda s: re.sub(r"\s+", "", s)


def style(p):
    ps = p.find(w("pPr") + "/" + w("pStyle"))
    return ps.get(w("val")) if ps is not None else ""


def cell_text(tc):
    return " ".join(ptext(x) for x in tc.findall(w("p"))).strip()


def row_label(p):
    tr = next((a for a in p.iterancestors(w("tr"))), None)
    if tr is None:
        return "", ""
    tcs = tr.findall(w("tc"))
    label = cell_text(tcs[0]) if tcs else ""
    tc = next(p.iterancestors(w("tc")))
    ci = tcs.index(tc)
    tbl = tr.getparent()
    first = tbl.find(w("tr"))
    if ci > 0 and first is not None and first is not tr:
        htcs = first.findall(w("tc"))
        if ci < len(htcs):
            head = cell_text(htcs[ci])
            if head and head != label:
                return f"{label}, {head}", label
    return label, label


def disp_pre(s, n=48):
    s = s.rstrip()
    if len(s) <= n:
        return s.strip()
    cut = s[-n:]
    return "..." + (cut.split(" ", 1)[1] if " " in cut else cut)


items, h1, h2, seen = [], "", "", set()
for p in body.iter(w("p")):
    st, t = style(p), ptext(p)
    if st.startswith("TOC"):
        continue
    if st == "Heading1":
        h1, h2 = t.strip(), ""
        continue
    if st == "Heading2":
        h2 = t.strip()
        continue
    for m in re.finditer(r"\[[^\[\]]{1,400}\]", t):
        rl, rfirst = row_label(p)
        items.append({"section": h2 or h1, "heading": h2 or h1, "row": rl, "rowfirst": rfirst,
                      "placeholder": m.group(0),
                      "context": t.strip(), "pre": t[max(0, m.start() - 30):m.start()],
                      "pre_disp": disp_pre(t[:m.start()])})

doc = pymupdf.open(pdf)
pages = [N(pg.get_text()) for pg in doc]


def find_page(needles, start):
    for nd in needles:
        nd = N(nd)
        if len(nd) < 4:
            continue
        for i in range(start, len(pages)):
            if nd in pages[i]:
                return i + 1
    return None


for it in items:
    hp = find_page([it["heading"]], 2) or 3
    key = N(it["placeholder"])
    needles = [it["pre"] + it["placeholder"]]
    if it["rowfirst"]:
        needles.append(it["rowfirst"][:40])
    if len(key) >= 12:
        needles.append(it["placeholder"][:60])
    it["page"] = find_page(needles, hp - 1)
json.dump(items, open(out, "w"), indent=1)
print(len(items), "placeholders;", sum(1 for i in items if i["page"] is None), "without a page")
