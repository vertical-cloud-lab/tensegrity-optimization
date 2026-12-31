"""Minimal tracked-change editor for a .docx unpacked into a directory.

All edits are written as Word revisions (w:ins / w:del, paragraph-mark and
row revisions) by one author, and comments are added as Word threaded
comments (comments.xml + commentsExtended/Ids/Extensible), so the result can
be reviewed with Accept / Reject in Word.
"""
import copy
import random
import re

from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W14 = "http://schemas.microsoft.com/office/word/2010/wordml"
W15 = "http://schemas.microsoft.com/office/word/2012/wordml"
W16CID = "http://schemas.microsoft.com/office/word/2016/wordml/cid"
W16CEX = "http://schemas.microsoft.com/office/word/2018/wordml/cex"
W16DU = "http://schemas.microsoft.com/office/word/2023/wordml/word16du"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
XML = "http://www.w3.org/XML/1998/namespace"


def w(tag):
    return "{%s}%s" % (W, tag)


PPR_ORDER = [
    "pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr",
    "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap",
    "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd",
    "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc",
    "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr",
    "sectPr", "pPrChange",
]
RPR_ORDER = [
    "ins", "del", "moveFrom", "moveTo",
    "rStyle", "rFonts", "b", "bCs", "i", "iCs", "caps", "smallCaps", "strike", "dstrike", "outline",
    "shadow", "emboss", "imprint", "noProof", "snapToGrid", "vanish", "webHidden", "color", "spacing",
    "w", "kern", "position", "sz", "szCs", "highlight", "u", "effect", "bdr", "shd", "fitText",
    "vertAlign", "rtl", "cs", "em", "lang", "eastAsianLayout", "specVanish", "oMath", "rPrChange",
]
TRPR_ORDER = [
    "cnfStyle", "divId", "gridBefore", "gridAfter", "wBefore", "wAfter", "cantSplit", "trHeight",
    "tblHeader", "tblCellSpacing", "jc", "hidden", "ins", "del", "trPrChange",
]


def insert_ordered(parent, child, order):
    """Insert child into parent respecting the schema sequence `order`."""
    name = etree.QName(child).localname
    idx = order.index(name)
    for i, existing in enumerate(parent):
        en = etree.QName(existing).localname
        if en in order and order.index(en) > idx:
            existing.addprevious(child)
            return child
    parent.append(child)
    return child


def get_or_make(parent, name, order):
    el = parent.find(w(name))
    if el is None:
        el = insert_ordered(parent, etree.Element(w(name)), order)
    return el


def run_text(r):
    out = []
    for ch in r:
        if ch.tag == w("t"):
            out.append(ch.text or "")
        elif ch.tag == w("tab"):
            out.append("\t")
        elif ch.tag in (w("br"), w("cr")):
            out.append("\n")
        elif ch.tag == w("noBreakHyphen"):
            out.append("-")
    return "".join(out)


def is_deleted(el, stop):
    anc = el.getparent()
    while anc is not None and anc is not stop:
        if anc.tag in (w("del"), w("moveFrom")):
            return True
        anc = anc.getparent()
    return False


def owner_p(el):
    anc = el.getparent()
    while anc is not None and anc.tag != w("p"):
        anc = anc.getparent()
    return anc


def visible_runs(p):
    out = []
    for r in p.iter(w("r")):
        if owner_p(r) is not p:
            continue
        if is_deleted(r, p):
            continue
        out.append((r, run_text(r)))
    return out


def ptext(p):
    return "".join(t for _, t in visible_runs(p))


class TrackDoc:
    CONTAINERS = ("ins", "del", "moveTo", "moveFrom", "hyperlink", "smartTag", "customXml")

    def __init__(self, xdir, author="Claude", initials="CL", date="2026-12-18T20:00:00Z"):
        self.dir = xdir
        self.author = author
        self.initials = initials
        self.date = date
        self.parser = etree.XMLParser(remove_blank_text=False)
        self.trees = {}
        for name in ["document", "comments", "commentsExtended", "commentsIds", "commentsExtensible",
                     "numbering", "footer1", "people", "settings"]:
            self.trees[name] = etree.parse(f"{xdir}/word/{name}.xml", self.parser)
        self.root = self.trees["document"].getroot()
        self.body = self.root.find(w("body"))
        self.used_ids = set()
        self.used_pids = set()
        self.used_durable = set()
        self.used_docpr = set()
        for name, tree in self.trees.items():
            for el in tree.iter():
                for k, v in el.attrib.items():
                    if k == w("id"):
                        try:
                            self.used_ids.add(int(v))
                        except ValueError:
                            pass
                    elif k in ("{%s}paraId" % W14, "{%s}textId" % W14, "{%s}paraId" % W15,
                               "{%s}paraIdParent" % W15, "{%s}paraId" % W16CID):
                        self.used_pids.add(v.upper())
                    elif k in ("{%s}durableId" % W16CID, "{%s}durableId" % W16CEX):
                        self.used_durable.add(v.upper())
        for el in self.root.iter("{%s}docPr" % WP):
            self.used_docpr.add(int(el.get("id")))
        self._next_id = 90000
        self.rng = random.Random(115)
        self.comment_log = []  # (cid, parent_cid, text)

    # ---------- ids ----------
    def new_id(self):
        while self._next_id in self.used_ids:
            self._next_id += 1
        self.used_ids.add(self._next_id)
        return str(self._next_id)

    def new_pid(self):
        while True:
            v = "%08X" % self.rng.randint(0x10000000, 0x7FFFFFFE)
            if v not in self.used_pids:
                self.used_pids.add(v)
                return v

    def new_durable(self):
        while True:
            v = "%08X" % self.rng.randint(0x10000000, 0x7FFFFFFE)
            if v not in self.used_durable:
                self.used_durable.add(v)
                return v

    def new_docpr(self):
        n = max(self.used_docpr | {0}) + 1
        self.used_docpr.add(n)
        return n

    # ---------- revision elements ----------
    def _rev(self, name):
        el = etree.Element(w(name))
        el.set(w("id"), self.new_id())
        el.set(w("author"), self.author)
        el.set(w("date"), self.date)
        return el

    def make_ins(self):
        return self._rev("ins")

    def make_del(self):
        return self._rev("del")

    # ---------- finding ----------
    def paragraphs(self, root=None):
        root = self.body if root is None else root
        return [p for p in root.iter(w("p"))]

    def find_p(self, needle, nth=0, within=None, exact=False):
        hits = []
        for p in self.paragraphs(within):
            t = ptext(p)
            if (t.strip() == needle) if exact else (needle in t):
                hits.append(p)
        if len(hits) <= nth:
            raise KeyError("paragraph not found (%d hits): %r" % (len(hits), needle))
        if nth == 0 and len(hits) > 1 and not exact:
            raise KeyError("ambiguous paragraph (%d hits): %r" % (len(hits), needle))
        return hits[nth]

    def find_p_any(self, needle, nth=0, within=None):
        hits = [p for p in self.paragraphs(within) if needle in ptext(p)]
        if len(hits) <= nth:
            raise KeyError("paragraph not found: %r" % needle)
        return hits[nth]

    def table_of(self, el):
        anc = el
        while anc is not None and anc.tag != w("tbl"):
            anc = anc.getparent()
        return anc

    def row_of(self, el):
        anc = el
        while anc is not None and anc.tag != w("tr"):
            anc = anc.getparent()
        return anc

    # ---------- run surgery ----------
    @staticmethod
    def _split_run(r, k):
        texts = [c for c in r if c.tag in (w("t"), w("tab"), w("br"), w("cr"), w("noBreakHyphen"))]
        if len(texts) != 1 or texts[0].tag != w("t"):
            raise ValueError("cannot split complex run: %r" % run_text(r))
        t = texts[0]
        s = t.text or ""
        left = copy.deepcopy(r)
        lt = [c for c in left if c.tag == w("t")][0]
        lt.text = s[:k]
        lt.set("{%s}space" % XML, "preserve")
        t.text = s[k:]
        t.set("{%s}space" % XML, "preserve")
        r.addprevious(left)
        return left, r

    def _split_at(self, p, offset):
        pos = 0
        for r, t in visible_runs(p):
            if pos < offset < pos + len(t):
                self._split_run(r, offset - pos)
                return
            pos += len(t)

    def isolate(self, p, needle, nth=0):
        full = ptext(p)
        start = -1
        for _ in range(nth + 1):
            start = full.find(needle, start + 1)
            if start < 0:
                raise KeyError("text not found in paragraph: %r in %r" % (needle, full[:120]))
        end = start + len(needle)
        self._split_at(p, start)
        self._split_at(p, end)
        sel = []
        pos = 0
        for r, t in visible_runs(p):
            if t and pos >= start and pos + len(t) <= end:
                sel.append(r)
            pos += len(t)
        return sel

    def _climb_split(self, target, after=True):
        """Move target out of revision/hyperlink containers by splitting them.
        Returns the top-level element after (or before) which new content goes."""
        while True:
            parent = target.getparent()
            if parent is None or etree.QName(parent).localname not in self.CONTAINERS:
                return target
            if after:
                following = list(target.itersiblings())
                if following:
                    clone = copy.copy(parent)
                    for c in list(clone):
                        clone.remove(c)
                    if parent.get(w("id")) is not None and parent.tag != w("hyperlink"):
                        clone.set(w("id"), self.new_id())
                    for f in following:
                        clone.append(f)
                    parent.addnext(clone)
            else:
                preceding = list(target.itersiblings(preceding=True))
                if preceding:
                    clone = copy.copy(parent)
                    for c in list(clone):
                        clone.remove(c)
                    if parent.get(w("id")) is not None and parent.tag != w("hyperlink"):
                        clone.set(w("id"), self.new_id())
                    for f in reversed(preceding):
                        clone.append(f)
                    parent.addprevious(clone)
            target = parent

    def _clean_rpr(self, rpr, highlight=None, keep_bold=True):
        rpr = copy.deepcopy(rpr) if rpr is not None else etree.Element(w("rPr"))
        for tag in ("rStyle", "highlight", "u", "vanish", "ins", "del", "rPrChange"):
            for el in rpr.findall(w(tag)):
                rpr.remove(el)
        col = rpr.find(w("color"))
        if col is not None and col.get(w("val"), "").upper() == "0563C1":
            rpr.remove(col)
        if not keep_bold:
            for tag in ("b", "bCs"):
                for el in rpr.findall(w(tag)):
                    rpr.remove(el)
        if highlight:
            hl = etree.Element(w("highlight"))
            hl.set(w("val"), highlight)
            insert_ordered(rpr, hl, RPR_ORDER)
        return rpr

    def make_run(self, text, rpr=None, highlight=None, bold=None, italic=None, size=None, color=None):
        r = etree.Element(w("r"))
        rp = self._clean_rpr(rpr, highlight=highlight)
        if bold is not None:
            for tag in ("b", "bCs"):
                for el in rp.findall(w(tag)):
                    rp.remove(el)
            if bold:
                insert_ordered(rp, etree.Element(w("b")), RPR_ORDER)
        if italic:
            insert_ordered(rp, etree.Element(w("i")), RPR_ORDER)
        if size:
            for el in rp.findall(w("sz")):
                rp.remove(el)
            e = etree.Element(w("sz"))
            e.set(w("val"), str(size))
            insert_ordered(rp, e, RPR_ORDER)
        if color:
            for el in rp.findall(w("color")):
                rp.remove(el)
            e = etree.Element(w("color"))
            e.set(w("val"), color)
            insert_ordered(rp, e, RPR_ORDER)
        if len(rp):
            r.append(rp)
        t = etree.SubElement(r, w("t"))
        t.text = text
        t.set("{%s}space" % XML, "preserve")
        return r

    def runs_from_spec(self, spec, base_rpr=None):
        """spec: str, or list of str / (str, dict) where dict may hold
        highlight/bold/italic/size/color.  "[...]" segments in a plain str are
        highlighted light gray automatically (placeholder convention)."""
        if isinstance(spec, str):
            spec = [spec]
        runs = []
        for item in spec:
            if isinstance(item, tuple):
                txt, opts = item
                runs.append(self.make_run(txt, base_rpr, **opts))
                continue
            for part in re.split(r"(\[[^\]]*\])", item):
                if not part:
                    continue
                hl = "lightGray" if part.startswith("[") and part.endswith("]") else None
                runs.append(self.make_run(part, base_rpr, highlight=hl))
        return runs

    def _ins_with(self, runs):
        ins = self.make_ins()
        for r in runs:
            ins.append(r)
        return ins

    # ---------- deletions ----------
    def _delete_run(self, r):
        parent = r.getparent()
        if parent.tag == w("ins") and parent.get(w("author")) == self.author:
            parent.remove(r)
            if len(parent) == 0:
                parent.getparent().remove(parent)
            return None
        for t in r.findall(w("t")):
            t.tag = w("delText")
        for t in r.findall(w("instrText")):
            t.tag = w("delInstrText")
        d = self.make_del()
        parent.replace(r, d)
        d.append(r)
        return d

    def delete_runs(self, runs):
        last = None
        for r in runs:
            d = self._delete_run(r)
            if d is not None:
                last = d
        return last

    def _field_runs(self, p):
        """Return list of (begin_idx, sep_idx, end_idx) over the ordered run list of p."""
        runs = [r for r in p.iter(w("r")) if owner_p(r) is p and not is_deleted(r, p)]
        fields, stack = [], []
        for i, r in enumerate(runs):
            fc = r.find(w("fldChar"))
            if fc is None:
                continue
            typ = fc.get(w("fldCharType"))
            if typ == "begin":
                stack.append([i, None])
            elif typ == "separate" and stack:
                stack[-1][1] = i
            elif typ == "end" and stack:
                b, s = stack.pop()
                fields.append((b, s, i))
        return runs, fields

    def delete_text(self, p, needle, nth=0, whole_fields=True):
        sel = self.isolate(p, needle, nth)
        if whole_fields:
            runs, fields = self._field_runs(p)
            idx = {id(r): i for i, r in enumerate(runs)}
            sel_idx = sorted(idx[id(r)] for r in sel if id(r) in idx)
            extra = []
            for b, s, e in fields:
                if s is None:
                    continue
                res = [runs[i] for i in range(s + 1, e) if run_text(runs[i])]
                if res and all(idx[id(r)] in sel_idx for r in res):
                    extra += [runs[i] for i in range(b, e + 1) if runs[i] not in sel]
            if extra:
                order = {id(r): i for i, r in enumerate(runs)}
                sel = sorted(set(sel) | set(extra), key=lambda r: order.get(id(r), 0))
        return self.delete_runs(sel)

    # ---------- insertions ----------
    def insert_after_el(self, el, spec, base_rpr=None):
        target = self._climb_split(el, after=True)
        ins = self._ins_with(self.runs_from_spec(spec, base_rpr))
        target.addnext(ins)
        return ins

    def insert_before_el(self, el, spec, base_rpr=None):
        target = self._climb_split(el, after=False)
        ins = self._ins_with(self.runs_from_spec(spec, base_rpr))
        target.addprevious(ins)
        return ins

    def replace(self, p, old, new, nth=0):
        sel = self.isolate(p, old, nth)
        base = sel[0].find(w("rPr"))
        base = copy.deepcopy(base) if base is not None else None
        # insert first, while sel[-1] is still in the tree: deleting one of our own
        # insertions removes the run outright, which would leave nothing to anchor on
        ins = self.insert_after_el(sel[-1], new, base) if new else None
        self.delete_runs(sel)
        return ins

    def insert_after_text(self, p, anchor_text, new, nth=0):
        sel = self.isolate(p, anchor_text, nth)
        base = sel[-1].find(w("rPr"))
        return self.insert_after_el(sel[-1], new, copy.deepcopy(base) if base is not None else None)

    def insert_before_text(self, p, anchor_text, new, nth=0):
        sel = self.isolate(p, anchor_text, nth)
        base = sel[0].find(w("rPr"))
        return self.insert_before_el(sel[0], new, copy.deepcopy(base) if base is not None else None)

    def append_text(self, p, new):
        vr = visible_runs(p)
        textruns = [r for r, t in vr if t]
        if textruns:
            base = textruns[-1].find(w("rPr"))
            return self.insert_after_el(textruns[-1], new, copy.deepcopy(base) if base is not None else None)
        ins = self._ins_with(self.runs_from_spec(new))
        p.append(ins)
        return ins

    def prepend_text(self, p, new):
        vr = [r for r, t in visible_runs(p) if t]
        if vr:
            base = vr[0].find(w("rPr"))
            return self.insert_before_el(vr[0], new, copy.deepcopy(base) if base is not None else None)
        ins = self._ins_with(self.runs_from_spec(new))
        p.append(ins)
        return ins

    # ---------- paragraphs ----------
    def mark_para(self, p, kind):
        ppr = p.find(w("pPr"))
        if ppr is None:
            ppr = etree.Element(w("pPr"))
            p.insert(0, ppr)
        rpr = get_or_make(ppr, "rPr", PPR_ORDER)
        if rpr.find(w(kind)) is None:
            insert_ordered(rpr, self._rev(kind), RPR_ORDER)

    def delete_paragraph(self, p, mark=True):
        runs = [r for r in p.iter(w("r")) if owner_p(r) is p and not is_deleted(r, p)
                and r.find(w("commentReference")) is None]
        self.delete_runs(runs)
        if mark:
            self.mark_para(p, "del")

    def delete_cell_text(self, tc):
        for p in tc.iter(w("p")):
            runs = [r for r in p.iter(w("r")) if owner_p(r) is p and not is_deleted(r, p)
                    and r.find(w("commentReference")) is None and r.find(w("fldChar")) is None
                    and r.getparent().tag != w("sdtContent")]
            self.delete_runs(runs)
            if p is not tc.findall(w("p"))[-1]:
                self.mark_para(p, "del")

    def new_paragraph(self, spec, style=None, like=None, num_id=None, keep_num=True, base_rpr=None,
                      jc=None, spacing_after=None):
        p = etree.Element(w("p"))
        p.set("{%s}paraId" % W14, self.new_pid())
        p.set("{%s}textId" % W14, "77777777")
        if like is not None and like.find(w("pPr")) is not None:
            ppr = copy.deepcopy(like.find(w("pPr")))
            for tag in ("rPr", "pPrChange", "sectPr"):
                for el in ppr.findall(w(tag)):
                    ppr.remove(el)
            if not keep_num:
                for el in ppr.findall(w("numPr")):
                    ppr.remove(el)
        else:
            ppr = etree.Element(w("pPr"))
        if style:
            for el in ppr.findall(w("pStyle")):
                ppr.remove(el)
            ps = etree.Element(w("pStyle"))
            ps.set(w("val"), style)
            insert_ordered(ppr, ps, PPR_ORDER)
        if num_id is not None:
            for el in ppr.findall(w("numPr")):
                ppr.remove(el)
            npr = etree.Element(w("numPr"))
            il = etree.SubElement(npr, w("ilvl"))
            il.set(w("val"), "0")
            ni = etree.SubElement(npr, w("numId"))
            ni.set(w("val"), str(num_id))
            insert_ordered(ppr, npr, PPR_ORDER)
        if jc:
            for el in ppr.findall(w("jc")):
                ppr.remove(el)
            e = etree.Element(w("jc"))
            e.set(w("val"), jc)
            insert_ordered(ppr, e, PPR_ORDER)
        if spacing_after is not None:
            for el in ppr.findall(w("spacing")):
                ppr.remove(el)
            e = etree.Element(w("spacing"))
            e.set(w("after"), str(spacing_after))
            insert_ordered(ppr, e, PPR_ORDER)
        p.append(ppr)
        self.mark_para(p, "ins")
        if spec:
            p.append(self._ins_with(self.runs_from_spec(spec, base_rpr)))
        return p

    def add_paragraphs_after(self, ref, items):
        """items: list of dicts with keys spec, style, like, num_id, keep_num, base_rpr.
        ref may be a paragraph or a table. Returns the list of new paragraphs."""
        out = []
        cur = ref
        for it in items:
            p = self.new_paragraph(**it)
            cur.addnext(p)
            cur = p
            out.append(p)
        return out

    def add_paragraphs_before(self, ref, items):
        out = []
        for it in items:
            p = self.new_paragraph(**it)
            ref.addprevious(p)
            out.append(p)
        return out

    def restyle(self, p, new_style):
        """Tracked paragraph style change."""
        ppr = p.find(w("pPr"))
        if ppr is None:
            ppr = etree.Element(w("pPr"))
            p.insert(0, ppr)
        old = copy.deepcopy(ppr)
        for tag in ("rPr", "pPrChange", "sectPr"):
            for el in old.findall(w(tag)):
                old.remove(el)
        for el in ppr.findall(w("pPrChange")):
            ppr.remove(el)
        for el in ppr.findall(w("pStyle")):
            ppr.remove(el)
        ps = etree.Element(w("pStyle"))
        ps.set(w("val"), new_style)
        insert_ordered(ppr, ps, PPR_ORDER)
        ch = self._rev("pPrChange")
        for k in (w("author"), w("date"), w("id")):
            pass
        ch.append(old)
        insert_ordered(ppr, ch, PPR_ORDER)

    # ---------- numbering ----------
    def new_num(self, abstract="7"):
        root = self.trees["numbering"].getroot()
        ids = [int(n.get(w("numId"))) for n in root.findall(w("num"))]
        nid = max(ids) + 1
        num = etree.SubElement(root, w("num"))
        num.set(w("numId"), str(nid))
        a = etree.SubElement(num, w("abstractNumId"))
        a.set(w("val"), abstract)
        lo = etree.SubElement(num, w("lvlOverride"))
        lo.set(w("ilvl"), "0")
        so = etree.SubElement(lo, w("startOverride"))
        so.set(w("val"), "1")
        return nid

    # ---------- tables ----------
    def delete_row(self, tr):
        trpr = tr.find(w("trPr"))
        if trpr is None:
            trpr = etree.Element(w("trPr"))
            tblprex = tr.find(w("tblPrEx"))
            if tblprex is not None:
                tblprex.addnext(trpr)
            else:
                tr.insert(0, trpr)
        if trpr.find(w("del")) is None:
            insert_ordered(trpr, self._rev("del"), TRPR_ORDER)
        for tc in tr.findall(w("tc")):
            for p in tc.iter(w("p")):
                runs = [r for r in p.iter(w("r")) if owner_p(r) is p and not is_deleted(r, p)
                        and r.find(w("commentReference")) is None]
                self.delete_runs(runs)

    def delete_table(self, tbl):
        for tr in tbl.findall(w("tr")):
            self.delete_row(tr)

    def _cell(self, width, paras_spec, shade=None, bold=False, size=20, vmerge=None):
        tc = etree.Element(w("tc"))
        tcpr = etree.SubElement(tc, w("tcPr"))
        tw = etree.SubElement(tcpr, w("tcW"))
        tw.set(w("w"), str(width))
        tw.set(w("type"), "dxa")
        if shade:
            sh = etree.SubElement(tcpr, w("shd"))
            sh.set(w("val"), "clear")
            sh.set(w("color"), "auto")
            sh.set(w("fill"), shade)
        if isinstance(paras_spec, (str, tuple)) or paras_spec is None:
            paras_spec = [paras_spec or ""]
        base = etree.Element(w("rPr"))
        if bold:
            etree.SubElement(base, w("b"))
        sz = etree.SubElement(base, w("sz"))
        sz.set(w("val"), str(size))
        for spec in paras_spec:
            p = etree.SubElement(tc, w("p"))
            p.set("{%s}paraId" % W14, self.new_pid())
            p.set("{%s}textId" % W14, "77777777")
            ppr = etree.SubElement(p, w("pPr"))
            sp = etree.SubElement(ppr, w("spacing"))
            sp.set(w("after"), "20")
            self.mark_para(p, "ins")
            if spec:
                if isinstance(spec, dict):
                    if spec.get("style"):
                        ps = etree.Element(w("pStyle"))
                        ps.set(w("val"), spec["style"])
                        insert_ordered(ppr, ps, PPR_ORDER)
                    if spec.get("num_id") is not None:
                        npr = etree.Element(w("numPr"))
                        il = etree.SubElement(npr, w("ilvl"))
                        il.set(w("val"), "0")
                        ni = etree.SubElement(npr, w("numId"))
                        ni.set(w("val"), str(spec["num_id"]))
                        insert_ordered(ppr, npr, PPR_ORDER)
                    spec = spec["spec"]
                p.append(self._ins_with(self.runs_from_spec(spec, base)))
        return tc

    def make_table(self, header, rows, widths, like_tbl=None, header_fill="D9E2F3", size=20,
                   first_col_bold=False):
        tbl = etree.Element(w("tbl"))
        if like_tbl is not None and like_tbl.find(w("tblPr")) is not None:
            tblpr = copy.deepcopy(like_tbl.find(w("tblPr")))
            for el in tblpr.findall(w("tblPrChange")):
                tblpr.remove(el)
            tw = tblpr.find(w("tblW"))
            if tw is not None:
                tw.set(w("w"), str(sum(widths)))
                tw.set(w("type"), "dxa")
            tbl.append(tblpr)
        else:
            tblpr = etree.SubElement(tbl, w("tblPr"))
            st = etree.SubElement(tblpr, w("tblStyle"))
            st.set(w("val"), "TableGrid")
            tw = etree.SubElement(tblpr, w("tblW"))
            tw.set(w("w"), str(sum(widths)))
            tw.set(w("type"), "dxa")
        grid = etree.SubElement(tbl, w("tblGrid"))
        for wd in widths:
            gc = etree.SubElement(grid, w("gridCol"))
            gc.set(w("w"), str(wd))
        all_rows = ([("H", header)] if header else []) + [("B", r) for r in rows]
        for kind, cells in all_rows:
            tr = etree.SubElement(tbl, w("tr"))
            tr.set("{%s}paraId" % W14, self.new_pid())
            tr.set("{%s}textId" % W14, "77777777")
            trpr = etree.SubElement(tr, w("trPr"))
            if kind == "H":
                etree.SubElement(trpr, w("tblHeader"))
            insert_ordered(trpr, self._rev("ins"), TRPR_ORDER)
            for ci, (wd, spec) in enumerate(zip(widths, cells)):
                tr.append(self._cell(wd, spec, shade=header_fill if kind == "H" else None,
                                     bold=(kind == "H") or (first_col_bold and ci == 0), size=size))
        return tbl

    def insert_table_after(self, ref, tbl, trailing_para=True):
        ref.addnext(tbl)
        if trailing_para:
            p = self.new_paragraph(None)
            tbl.addnext(p)
            return p
        return tbl

    def insert_row_after(self, tr_ref, cells, checkbox_col=None):
        """Insert a tracked row after tr_ref, copying tr_ref's cell properties.
        cells: list of specs (None keeps the cell empty)."""
        tr = etree.Element(w("tr"))
        tr.set("{%s}paraId" % W14, self.new_pid())
        tr.set("{%s}textId" % W14, "77777777")
        old_trpr = tr_ref.find(w("trPr"))
        trpr = copy.deepcopy(old_trpr) if old_trpr is not None else etree.Element(w("trPr"))
        for tag in ("ins", "del", "trPrChange"):
            for el in trpr.findall(w(tag)):
                trpr.remove(el)
        insert_ordered(trpr, self._rev("ins"), TRPR_ORDER)
        tr.append(trpr)
        for ci, tc_ref in enumerate(tr_ref.findall(w("tc"))):
            tc = etree.SubElement(tr, w("tc"))
            tcpr = tc_ref.find(w("tcPr"))
            if tcpr is not None:
                tcpr = copy.deepcopy(tcpr)
                for tag in ("cellIns", "cellDel", "tcPrChange"):
                    for el in tcpr.findall(w(tag)):
                        tcpr.remove(el)
                tc.append(tcpr)
            p_ref = tc_ref.find(w("p"))
            p = etree.SubElement(tc, w("p"))
            p.set("{%s}paraId" % W14, self.new_pid())
            p.set("{%s}textId" % W14, "77777777")
            if p_ref is not None and p_ref.find(w("pPr")) is not None:
                ppr = copy.deepcopy(p_ref.find(w("pPr")))
                for tag in ("rPr", "pPrChange"):
                    for el in ppr.findall(w(tag)):
                        ppr.remove(el)
                p.append(ppr)
            self.mark_para(p, "ins")
            spec = cells[ci] if ci < len(cells) else None
            ref_runs = [r for r, t in visible_runs(p_ref)] if p_ref is not None else []
            base = None
            for r in ref_runs:
                if r.find(w("rPr")) is not None and r.getparent().tag != w("sdtContent"):
                    base = copy.deepcopy(r.find(w("rPr")))
                    break
            if ci == checkbox_col:
                sdt = p_ref.find(w("sdt")) if p_ref is not None else None
                if sdt is not None:
                    sdt = copy.deepcopy(sdt)
                    sid = sdt.find(w("sdtPr") + "/" + w("id"))
                    if sid is not None:
                        sid.set(w("val"), str(self.rng.randint(100000000, 2000000000)))
                    content = sdt.find(w("sdtContent"))
                    for r in list(content):
                        if r.tag == w("r"):
                            ins = self.make_ins()
                            content.replace(r, ins)
                            ins.append(r)
                    p.append(sdt)
                continue
            if spec:
                p.append(self._ins_with(self.runs_from_spec(spec, base)))
        tr_ref.addnext(tr)
        return tr

    # ---------- comments ----------
    def _comment_parts(self, text, parent_cid=None):
        cid = self.new_id()
        croot = self.trees["comments"].getroot()
        c = etree.SubElement(croot, w("comment"))
        c.set(w("id"), cid)
        c.set(w("author"), self.author)
        c.set(w("date"), self.date)
        c.set(w("initials"), self.initials)
        paras = [t for t in text.split("\n") if t.strip()] or [""]
        last_pid = None
        for i, para in enumerate(paras):
            p = etree.SubElement(c, w("p"))
            last_pid = self.new_pid()
            p.set("{%s}paraId" % W14, last_pid)
            p.set("{%s}textId" % W14, "77777777")
            ppr = etree.SubElement(p, w("pPr"))
            ps = etree.SubElement(ppr, w("pStyle"))
            ps.set(w("val"), "CommentText")
            if i == 0:
                r = etree.SubElement(p, w("r"))
                rpr = etree.SubElement(r, w("rPr"))
                rs = etree.SubElement(rpr, w("rStyle"))
                rs.set(w("val"), "CommentReference")
                etree.SubElement(r, w("annotationRef"))
            r = etree.SubElement(p, w("r"))
            t = etree.SubElement(r, w("t"))
            t.text = para
            t.set("{%s}space" % XML, "preserve")
        # commentsExtended
        ex_root = self.trees["commentsExtended"].getroot()
        ex = etree.SubElement(ex_root, "{%s}commentEx" % W15)
        ex.set("{%s}paraId" % W15, last_pid)
        if parent_cid is not None:
            ex.set("{%s}paraIdParent" % W15, self.comment_last_pid(parent_cid))
        ex.set("{%s}done" % W15, "0")
        dur = self.new_durable()
        ids_root = self.trees["commentsIds"].getroot()
        ci = etree.SubElement(ids_root, "{%s}commentId" % W16CID)
        ci.set("{%s}paraId" % W16CID, last_pid)
        ci.set("{%s}durableId" % W16CID, dur)
        cx_root = self.trees["commentsExtensible"].getroot()
        cx = etree.SubElement(cx_root, "{%s}commentExtensible" % W16CEX)
        cx.set("{%s}durableId" % W16CEX, dur)
        cx.set("{%s}dateUtc" % W16CEX, self.date)
        self.comment_log.append((cid, parent_cid, text))
        return cid

    def comment_last_pid(self, cid):
        croot = self.trees["comments"].getroot()
        for c in croot.findall(w("comment")):
            if c.get(w("id")) == str(cid):
                return c.findall(w("p"))[-1].get("{%s}paraId" % W14)
        raise KeyError("comment %s not found" % cid)

    def thread_ids(self, cid):
        pid_of = {}
        croot = self.trees["comments"].getroot()
        for c in croot.findall(w("comment")):
            pid_of[c.findall(w("p"))[-1].get("{%s}paraId" % W14)] = c.get(w("id"))
        parent_pid = self.comment_last_pid(cid)
        out = {str(cid)}
        for ex in self.trees["commentsExtended"].getroot():
            if ex.get("{%s}paraIdParent" % W15) == parent_pid:
                out.add(pid_of.get(ex.get("{%s}paraId" % W15)))
        return out

    def _ref_run(self, cid):
        r = etree.Element(w("r"))
        rpr = etree.SubElement(r, w("rPr"))
        rs = etree.SubElement(rpr, w("rStyle"))
        rs.set(w("val"), "CommentReference")
        cr = etree.SubElement(r, w("commentReference"))
        cr.set(w("id"), cid)
        return r

    def reply(self, parent_cid, text):
        parent_cid = str(parent_cid)
        cid = self._comment_parts(text, parent_cid)
        tids = self.thread_ids(parent_cid)
        start = None
        for el in self.root.iter(w("commentRangeStart")):
            if el.get(w("id")) == parent_cid:
                start = el
                break
        refrun = None
        for el in self.root.iter(w("commentReference")):
            if el.get(w("id")) == parent_cid:
                refrun = el.getparent()
                break
        if refrun is None:
            raise KeyError("no reference for comment %s" % parent_cid)
        rs = etree.Element(w("commentRangeStart"))
        rs.set(w("id"), cid)
        if start is not None:
            start.addnext(rs)
        # walk forward past thread range-ends and reference runs
        last = refrun
        nxt = last.getnext()
        while nxt is not None:
            if nxt.tag == w("commentRangeEnd") and nxt.get(w("id")) in tids:
                last = nxt
            elif nxt.tag == w("r") and nxt.find(w("commentReference")) is not None and \
                    nxt.find(w("commentReference")).get(w("id")) in tids:
                last = nxt
            else:
                break
            nxt = last.getnext()
        re_ = etree.Element(w("commentRangeEnd"))
        re_.set(w("id"), cid)
        last.addnext(re_)
        re_.addnext(self._ref_run(cid))
        return cid

    def comment_on(self, first_el, last_el, text):
        """New top-level comment spanning first_el..last_el (siblings or not)."""
        cid = self._comment_parts(text)
        rs = etree.Element(w("commentRangeStart"))
        rs.set(w("id"), cid)
        first_el.addprevious(rs)
        re_ = etree.Element(w("commentRangeEnd"))
        re_.set(w("id"), cid)
        last_el.addnext(re_)
        re_.addnext(self._ref_run(cid))
        return cid

    def comment_text(self, p, needle, text, nth=0):
        sel = self.isolate(p, needle, nth)
        return self.comment_on(sel[0], sel[-1], text)

    def comment_para(self, p, text):
        kids = [c for c in p if c.tag != w("pPr")]
        if not kids:
            r = etree.SubElement(p, w("r"))
            kids = [r]
        return self.comment_on(kids[0], kids[-1], text)

    # ---------- people / save ----------
    def ensure_person(self):
        root = self.trees["people"].getroot()
        for el in root:
            if el.get("{%s}author" % W15) == self.author:
                return
        pe = etree.SubElement(root, "{%s}person" % W15)
        pe.set("{%s}author" % W15, self.author)
        pi = etree.SubElement(pe, "{%s}presenceInfo" % W15)
        pi.set("{%s}providerId" % W15, "None")
        pi.set("{%s}userId" % W15, self.author)

    def save(self):
        self.ensure_person()
        for name, tree in self.trees.items():
            tree.write(f"{self.dir}/word/{name}.xml", xml_declaration=True, encoding="UTF-8",
                       standalone=True)


# ---------------------------------------------------------------- extras
def _is_toc(p):
    ps = p.find(w("pPr") + "/" + w("pStyle"))
    return ps is not None and ps.get(w("val"), "").upper().startswith("TOC")


def find_body_p(doc, needle, nth=None, within=None, exact=False):
    hits = []
    for p in doc.paragraphs(within):
        if _is_toc(p):
            continue
        t = ptext(p)
        if (t.strip() == needle.strip()) if exact else (needle in t):
            hits.append(p)
    if len(hits) <= (nth or 0):
        raise KeyError("paragraph not found (%d hits): %r" % (len(hits), needle))
    if nth is None and len(hits) > 1:
        raise KeyError("ambiguous paragraph (%d hits): %r :: %s" % (
            len(hits), needle, [ptext(h)[:60] for h in hits]))
    return hits[nth or 0]


TrackDoc.P = find_body_p


def restyle2(self, p, new_style, drop_num=False, num_id=None):
    ppr = p.find(w("pPr"))
    if ppr is None:
        ppr = etree.Element(w("pPr"))
        p.insert(0, ppr)
    old = copy.deepcopy(ppr)
    for tag in ("rPr", "pPrChange", "sectPr"):
        for el in old.findall(w(tag)):
            old.remove(el)
    for el in ppr.findall(w("pPrChange")):
        ppr.remove(el)
    for el in ppr.findall(w("pStyle")):
        ppr.remove(el)
    if new_style:
        ps = etree.Element(w("pStyle"))
        ps.set(w("val"), new_style)
        insert_ordered(ppr, ps, PPR_ORDER)
    if drop_num or num_id is not None:
        for el in ppr.findall(w("numPr")):
            ppr.remove(el)
    if num_id is not None:
        npr = etree.Element(w("numPr"))
        il = etree.SubElement(npr, w("ilvl"))
        il.set(w("val"), "0")
        ni = etree.SubElement(npr, w("numId"))
        ni.set(w("val"), str(num_id))
        insert_ordered(ppr, npr, PPR_ORDER)
    ch = self._rev("pPrChange")
    ch.append(old)
    insert_ordered(ppr, ch, PPR_ORDER)


TrackDoc.restyle = restyle2


def unmark_para_del(self, p):
    """Remove someone else's paragraph-mark deletion (used once, for an
    accidental merge; reported in a comment)."""
    rpr = p.find(w("pPr") + "/" + w("rPr"))
    if rpr is not None:
        for el in rpr.findall(w("del")):
            rpr.remove(el)


TrackDoc.unmark_para_del = unmark_para_del


def clone_inserted(self, el):
    """Deep-copy a paragraph or table as content inserted by self.author:
    keeps current text (others' insertions accepted, deletions dropped),
    strips comments, renews ids."""
    c = copy.deepcopy(el)
    for tag in ("commentRangeStart", "commentRangeEnd"):
        for x in list(c.iter(w(tag))):
            x.getparent().remove(x)
    for x in list(c.iter(w("commentReference"))):
        r = x.getparent()
        r.getparent().remove(r)
    for tag in ("del", "moveFrom"):
        for x in list(c.iter(w(tag))):
            par = x.getparent()
            if par.tag in (w("rPr"), w("trPr")):
                par.remove(x)
            else:
                par.remove(x)
    for tag in ("ins", "moveTo"):
        for x in list(c.iter(w(tag))):
            par = x.getparent()
            if par.tag in (w("rPr"), w("trPr")):
                par.remove(x)
                continue
            idx = par.index(x)
            for i, ch in enumerate(list(x)):
                par.insert(idx + i, ch)
            par.remove(x)
    for tag in ("pPrChange", "rPrChange", "tblPrChange", "trPrChange", "tcPrChange"):
        for x in list(c.iter(w(tag))):
            x.getparent().remove(x)
    for x in c.iter():
        if x.get("{%s}paraId" % W14) is not None:
            x.set("{%s}paraId" % W14, self.new_pid())
            x.set("{%s}textId" % W14, "77777777")
    for x in c.iter("{%s}docPr" % WP):
        x.set("id", str(self.new_docpr()))
    for x in c.iter(w("bookmarkStart")):
        x.getparent().remove(x)
    for x in c.iter(w("bookmarkEnd")):
        x.getparent().remove(x)
    # wrap runs
    paras = [c] if c.tag == w("p") else list(c.iter(w("p")))
    for p in paras:
        kids = [k for k in p if k.tag in (w("r"), w("hyperlink"))]
        if kids:
            ins = self.make_ins()
            kids[0].addprevious(ins)
            for k in kids:
                ins.append(k)
        self.mark_para(p, "ins")
    for tr in c.iter(w("tr")):
        trpr = tr.find(w("trPr"))
        if trpr is None:
            trpr = etree.Element(w("trPr"))
            tr.insert(0, trpr)
        insert_ordered(trpr, self._rev("ins"), TRPR_ORDER)
    return c


TrackDoc.clone_inserted = clone_inserted


def add_image(self, path, name):
    import shutil
    shutil.copy(path, f"{self.dir}/word/media/{name}")
    rels_path = f"{self.dir}/word/_rels/document.xml.rels"
    rels = etree.parse(rels_path, self.parser)
    root = rels.getroot()
    ids = {r.get("Id") for r in root}
    n = 1000
    while f"rId{n}" in ids:
        n += 1
    rel = etree.SubElement(root, "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship")
    rel.set("Id", f"rId{n}")
    rel.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
    rel.set("Target", f"media/{name}")
    rels.write(rels_path, xml_declaration=True, encoding="UTF-8", standalone=True)
    return f"rId{n}"


TrackDoc.add_image = add_image


def drawing_run_like(self, src_run, rid=None, cx=None, cy=None):
    """Copy a run that holds a drawing; optionally swap the image and size."""
    r = copy.deepcopy(src_run)
    for x in r.iter("{%s}docPr" % WP):
        x.set("id", str(self.new_docpr()))
    A = "http://schemas.openxmlformats.org/drawingml/2006/main"
    if rid:
        for blip in r.iter("{%s}blip" % A):
            blip.set("{%s}embed" % R, rid)
    if cx and cy:
        for ext in r.iter("{%s}extent" % WP):
            ext.set("cx", str(cx))
            ext.set("cy", str(cy))
        for ext in r.iter("{%s}ext" % A):
            if ext.get("cx") is not None:
                ext.set("cx", str(cx))
                ext.set("cy", str(cy))
    return r


TrackDoc.drawing_run_like = drawing_run_like
