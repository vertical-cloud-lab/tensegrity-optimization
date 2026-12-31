"""Turn an unpacked .docx into a clean copy: accept every tracked change, remove
every comment (anchors and the comment parts), and optionally apply the release
clean-up (highlights, header/footer, table column, TOC, properties).

Usage:
  python finalize.py accept   <dir>              accept changes, empty the comment parts
  python finalize.py strip    <dir>              remove comment and people parts entirely
  python finalize.py release  <dir> [pages.json] release clean-up, TOC page numbers from pages.json
"""
import copy
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lxml import etree  # noqa: E402

from accept import accept  # noqa: E402

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W14 = "http://schemas.microsoft.com/office/word/2010/wordml"
XML = "http://www.w3.org/XML/1998/namespace"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
CP = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
DC = "http://purl.org/dc/elements/1.1/"
DCTERMS = "http://purl.org/dc/terms/"


def w(t):
    return "{%s}%s" % (W, t)


def load(path):
    return etree.parse(path, etree.XMLParser(remove_blank_text=False))


def save(tree, path):
    tree.write(path, xml_declaration=True, encoding="UTF-8", standalone=True)


def text_parts(d):
    return [f for f in ("document", "header1", "footer1", "footnotes", "endnotes")
            if os.path.exists(f"{d}/word/{f}.xml")]


def ptext(p):
    out = []
    for r in p.iter(w("r")):
        for ch in r:
            if ch.tag == w("t"):
                out.append(ch.text or "")
            elif ch.tag == w("tab"):
                out.append("\t")
    return "".join(out)


COMMENT_PARTS = ("comments", "commentsExtended", "commentsIds", "commentsExtensible")


def do_accept(d):
    for part in text_parts(d):
        path = f"{d}/word/{part}.xml"
        tree = load(path)
        root = tree.getroot()
        accept(root)
        # leftovers accept.py does not cover
        for tag in ("moveFromRangeStart", "moveFromRangeEnd", "moveToRangeStart", "moveToRangeEnd",
                    "customXmlInsRangeStart", "customXmlInsRangeEnd", "customXmlDelRangeStart",
                    "customXmlDelRangeEnd"):
            for el in list(root.iter(w(tag))):
                el.getparent().remove(el)
        for tcpr in root.iter(w("tcPr")):
            for tag in ("cellIns", "cellMerge"):
                for el in tcpr.findall(w(tag)):
                    tcpr.remove(el)
        save(tree, path)
    # empty the comment parts (kept so the tracked-change tools can still load them)
    for name in COMMENT_PARTS:
        path = f"{d}/word/{name}.xml"
        if os.path.exists(path):
            tree = load(path)
            root = tree.getroot()
            for c in list(root):
                root.remove(c)
            save(tree, path)


def do_strip(d):
    rels_path = f"{d}/word/_rels/document.xml.rels"
    rels = load(rels_path)
    drop = set(COMMENT_PARTS) | {"people"}
    for rel in list(rels.getroot()):
        target = rel.get("Target", "")
        if os.path.splitext(os.path.basename(target))[0] in drop:
            rels.getroot().remove(rel)
    save(rels, rels_path)
    ct_path = f"{d}/[Content_Types].xml"
    ct = load(ct_path)
    for ov in list(ct.getroot()):
        pn = ov.get("PartName", "")
        if pn.startswith("/word/") and os.path.splitext(os.path.basename(pn))[0] in drop:
            ct.getroot().remove(ov)
    save(ct, ct_path)
    for name in drop:
        path = f"{d}/word/{name}.xml"
        if os.path.exists(path):
            os.remove(path)
    # settings: stop tracking new edits by default
    st_path = f"{d}/word/settings.xml"
    st = load(st_path)
    for tag in ("trackRevisions", "revisionView"):
        for el in list(st.getroot().iter(w(tag))):
            el.getparent().remove(el)
    save(st, st_path)


def set_runs_text(p, old, new):
    """Plain (untracked) text replacement inside one paragraph's runs."""
    for t in p.iter(w("t")):
        if t.text and old in t.text:
            t.text = t.text.replace(old, new)
            t.set("{%s}space" % XML, "preserve")
            return True
    return False


def drop_column(tbl, col):
    grid = tbl.find(w("tblGrid"))
    cols = grid.findall(w("gridCol"))
    removed = int(cols[col].get(w("w")))
    keep = col - 1
    cols[keep].set(w("w"), str(int(cols[keep].get(w("w"))) + removed))
    grid.remove(cols[col])
    for tr in tbl.findall(w("tr")):
        tcs = tr.findall(w("tc"))
        if len(tcs) <= col:
            continue
        tcw = tcs[col].find(w("tcPr") + "/" + w("tcW"))
        add = int(tcw.get(w("w"))) if tcw is not None and tcw.get(w("type")) == "dxa" else removed
        tr.remove(tcs[col])
        kw = tcs[keep].find(w("tcPr") + "/" + w("tcW"))
        if kw is not None and kw.get(w("type")) == "dxa":
            kw.set(w("w"), str(int(kw.get(w("w"))) + add))


def rebuild_toc(root, pages):
    body = root.find(w("body"))
    paras = list(body.iter(w("p")))
    start = next(p for p in paras if any("TOC" in (i.text or "") for i in p.iter(w("instrText"))))
    # the TOC block: from start through the paragraph holding the field end
    block = []
    depth = 0
    for p in paras[paras.index(start):]:
        block.append(p)
        for fc in p.iter(w("fldChar")):
            t = fc.get(w("fldCharType"))
            depth += 1 if t == "begin" else (-1 if t == "end" else 0)
        if depth == 0:
            break
    styles = {}
    for p in block:
        st = p.find(w("pPr") + "/" + w("pStyle"))
        if st is not None and st.get(w("val")) not in styles:
            styles[st.get(w("val"))] = p
    lvl1 = next(k for k in styles if k.upper().startswith("TOC1"))
    lvl2 = next(k for k in styles if k.upper().startswith("TOC2"))
    # run formatting of an entry
    sample_r = None
    for r in block[1].iter(w("r")):
        if r.find(w("t")) is not None:
            sample_r = r
            break
    rpr = sample_r.find(w("rPr")) if sample_r is not None else None
    field_runs = []
    for r in start.findall(w("r")):
        field_runs.append(r)
        fc = r.find(w("fldChar"))
        if fc is not None and fc.get(w("fldCharType")) == "separate":
            break
    end_run = None
    for r in block[-1].iter(w("r")):
        fc = r.find(w("fldChar"))
        if fc is not None and fc.get(w("fldCharType")) == "end":
            end_run = r
    headings = []
    after = False
    for p in paras:
        if p is block[-1]:
            after = True
            continue
        if not after:
            continue
        st = p.find(w("pPr") + "/" + w("pStyle"))
        if st is None or st.get(w("val")) not in ("Heading1", "Heading2"):
            continue
        txt = re.sub(r"\s+", " ", ptext(p)).strip()
        if txt:
            headings.append((st.get(w("val")), txt))
    new = []
    for i, (lvl, txt) in enumerate(headings):
        p = etree.Element(w("p"))
        ref = styles[lvl1 if lvl == "Heading1" else lvl2]
        ppr = copy.deepcopy(ref.find(w("pPr")))
        p.append(ppr)
        if i == 0:
            for r in field_runs:
                p.append(copy.deepcopy(r))
        for piece in (txt, None, str(pages.get(txt, ""))):
            r = etree.SubElement(p, w("r"))
            if rpr is not None:
                r.append(copy.deepcopy(rpr))
            if piece is None:
                etree.SubElement(r, w("tab"))
            else:
                t = etree.SubElement(r, w("t"))
                t.text = piece
                t.set("{%s}space" % XML, "preserve")
        new.append(p)
    new[-1].append(copy.deepcopy(end_run))
    anchor = block[0]
    for p in new:
        anchor.addprevious(p)
    for p in block:
        p.getparent().remove(p)
    return headings


def do_release(d, pages_json=None):
    pages = json.load(open(pages_json)) if pages_json else {}
    path = f"{d}/word/document.xml"
    tree = load(path)
    root = tree.getroot()
    # 1. no highlighting left in a released document
    for hl in list(root.iter(w("highlight"))):
        hl.getparent().remove(hl)
    # 2. pre-test inspection table: drop the empty fourth ("Past problem") column
    for tbl in root.iter(w("tbl")):
        first = tbl.find(w("tr"))
        cells = [ptext(tc).strip() for tc in first.findall(w("tc"))] if first is not None else []
        if cells[:3] == ["Done", "Item", "Check"] and len(cells) == 4 and cells[3] == "":
            if all(not ptext(tr.findall(w("tc"))[3]).strip() for tr in tbl.findall(w("tr"))):
                drop_column(tbl, 3)
                print("dropped the empty fourth column of the pre-test inspection table")
    # 2b. keep table rows whole across page breaks (multi-row tables only)
    from tc import TRPR_ORDER, insert_ordered
    n = 0
    for tbl in root.iter(w("tbl")):
        rows = tbl.findall(w("tr"))
        if len(rows) < 2:
            continue
        for tr in rows:
            trpr = tr.find(w("trPr"))
            if trpr is None:
                trpr = etree.Element(w("trPr"))
                prex = tr.find(w("tblPrEx"))
                if prex is not None:
                    prex.addnext(trpr)
                else:
                    tr.insert(0, trpr)
            if trpr.find(w("cantSplit")) is None:
                insert_ordered(trpr, etree.Element(w("cantSplit")), TRPR_ORDER)
                n += 1
    print("rows kept whole:", n)
    # 2c. numbered lists: a "ListNumber" paragraph without its own numbering joins the list of
    #     its numbered neighbours, so each procedure counts 1, 2, 3... in Word and LibreOffice
    def style_of(p):
        st = p.find(w("pPr") + "/" + w("pStyle"))
        return st.get(w("val")) if st is not None else None

    def numpr_of(p):
        return p.find(w("pPr") + "/" + w("numPr"))

    from tc import PPR_ORDER
    fixed = 0
    for p in list(root.iter(w("p"))):
        if style_of(p) != "ListNumber" or numpr_of(p) is not None:
            continue
        src = None
        for sib in (p.getprevious(), p.getnext()):
            hop = sib
            # look past other un-numbered ListNumber paragraphs
            while hop is not None and hop.tag == w("p") and style_of(hop) == "ListNumber" and numpr_of(hop) is None:
                hop = hop.getprevious() if sib is p.getprevious() else hop.getnext()
            if hop is not None and hop.tag == w("p") and style_of(hop) == "ListNumber" and numpr_of(hop) is not None:
                src = numpr_of(hop)
                break
        if src is not None:
            insert_ordered(p.find(w("pPr")), copy.deepcopy(src), PPR_ORDER)
            fixed += 1
    print("list paragraphs joined to their list:", fixed)
    # 2d. no link to the project's issue tracker in the released SOP (keep the words)
    rels = load(f"{d}/word/_rels/document.xml.rels")
    targets = {r.get("Id"): r.get("Target", "") for r in rels.getroot()}
    R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    for h in list(root.iter(w("hyperlink"))):
        tgt = targets.get(h.get("{%s}id" % R_NS), "")
        if "github.com" in tgt:
            parent = h.getparent()
            idx = parent.index(h)
            for k, ch in enumerate(list(h)):
                rpr = ch.find(w("rPr")) if ch.tag == w("r") else None
                if rpr is not None:
                    for tag in ("rStyle", "u", "color"):
                        for el in rpr.findall(w(tag)):
                            rpr.remove(el)
                parent.insert(idx + k, ch)
            parent.remove(h)
            print("unlinked:", tgt)
    # 2e. hyperlinks left empty after their text was deleted
    for h in list(root.iter(w("hyperlink"))):
        if not "".join(t.text or "" for t in h.iter(w("t"))).strip():
            h.getparent().remove(h)
    # 3. table of contents
    heads = rebuild_toc(root, pages)
    print("TOC entries:", len(heads))
    save(tree, path)
    json.dump(heads, open(f"{d}/../headings.json", "w"), indent=1)
    # 4. header and footer (each old string sits inside a single run)
    for part, old, new in (("header1", "  |  DRAFT: not approved for use", ""),
                           ("footer1", "Revision 0.2 (draft), 2026-12-18", "Revision 1.0, 2026-12-20")):
        hp = f"{d}/word/{part}.xml"
        ht = load(hp)
        hits = 0
        for t in ht.getroot().iter(w("t")):
            if t.text and old in t.text:
                t.text = t.text.replace(old, new)
                t.set("{%s}space" % XML, "preserve")
                hits += 1
        print(part, "updated" if hits else "unchanged")
        save(ht, hp)
    # 5. document properties
    cp = f"{d}/docProps/core.xml"
    ct = load(cp)
    r = ct.getroot()

    def set_prop(ns, tag, val):
        el = r.find("{%s}%s" % (ns, tag))
        if el is None:
            el = etree.SubElement(r, "{%s}%s" % (ns, tag))
        el.text = val

    set_prop(DC, "title", "Drop Tower Standard Operating Procedure, revision 1.0")
    set_prop(DC, "subject", "Lansmont Model 23 drop tower, CB 152A (Smash Lab), BYU")
    set_prop(CP, "lastModifiedBy", "Marcus Madsen, Jinkwan Han")
    set_prop(DCTERMS, "modified", "2026-12-20T02:00:00Z")
    save(ct, cp)


if __name__ == "__main__":
    mode, d = sys.argv[1], sys.argv[2]
    if mode == "accept":
        do_accept(d)
    elif mode == "strip":
        do_strip(d)
    elif mode == "release":
        do_release(d, sys.argv[3] if len(sys.argv) > 3 else None)
