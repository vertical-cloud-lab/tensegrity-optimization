"""Accept every tracked change (any author) and strip comments: used only to
render a clean preview of what the document becomes once all suggestions are
accepted. Usage: python accept.py <unpacked-docx-dir>  (edits in place)."""
import sys

from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def w(t):
    return "{%s}%s" % (W, t)


def accept(root):
    # rows
    for tr in list(root.iter(w("tr"))):
        trpr = tr.find(w("trPr"))
        if trpr is not None and trpr.find(w("del")) is not None:
            tbl = tr.getparent()
            tbl.remove(tr)
            if not tbl.findall(w("tr")):
                tbl.getparent().remove(tbl)
        elif trpr is not None:
            for el in trpr.findall(w("ins")):
                trpr.remove(el)
    # run-level deletions / moves
    for tag in ("del", "moveFrom"):
        for el in list(root.iter(w(tag))):
            par = el.getparent()
            if par is None or par.tag in (w("rPr"), w("trPr")):
                continue
            par.remove(el)
    for tag in ("ins", "moveTo"):
        for el in list(root.iter(w(tag))):
            par = el.getparent()
            if par is None or par.tag in (w("rPr"), w("trPr")):
                continue
            idx = par.index(el)
            for i, ch in enumerate(list(el)):
                par.insert(idx + i, ch)
            par.remove(el)
    for tag in ("pPrChange", "rPrChange", "tblPrChange", "trPrChange", "tcPrChange", "sectPrChange",
                "tblGridChange", "numberingChange"):
        for el in list(root.iter(w(tag))):
            el.getparent().remove(el)
    # paragraph marks
    paras = list(root.iter(w("p")))
    for p in reversed(paras):
        ppr = p.find(w("pPr"))
        rpr = ppr.find(w("rPr")) if ppr is not None else None
        if rpr is None:
            continue
        for el in rpr.findall(w("ins")):
            rpr.remove(el)
        dels = rpr.findall(w("del"))
        if not dels:
            continue
        for el in dels:
            rpr.remove(el)
        content = [c for c in p if c.tag != w("pPr")]
        has_text = any(True for _ in p.iter(w("t"))) or any(True for _ in p.iter(w("drawing")))
        parent = p.getparent()
        siblings_p = [c for c in parent if c.tag == w("p")]
        if parent.tag == w("tc") and len(siblings_p) == 1:
            continue
        nxt = p.getnext()
        if not has_text:
            parent.remove(p)
        elif nxt is not None and nxt.tag == w("p"):
            nppr = nxt.find(w("pPr"))
            pos = 1 if nppr is not None else 0
            for i, c in enumerate(content):
                nxt.insert(pos + i, c)
            parent.remove(p)
    # comments
    for tag in ("commentRangeStart", "commentRangeEnd"):
        for el in list(root.iter(w(tag))):
            el.getparent().remove(el)
    for el in list(root.iter(w("commentReference"))):
        r = el.getparent()
        r.getparent().remove(r)


if __name__ == "__main__":
    d = sys.argv[1]
    for part in ("document", "footer1", "header1"):
        path = f"{d}/word/{part}.xml"
        tree = etree.parse(path)
        accept(tree.getroot())
        tree.write(path, xml_declaration=True, encoding="UTF-8", standalone=True)
