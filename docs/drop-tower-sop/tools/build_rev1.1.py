"""Build the revision 1.1 files of the drop tower SOP from the revision 1.0
release copy (issue #115, 2026-12-31).

  1. plan_wire_protector.py writes the wire protector edits into an unpacked
     copy of drop-tower-sop-rev1.0.docx as tracked changes (the "edits-tracked"
     file, for checking each edit).
  2. A second copy has every change accepted (finalize.py accept + strip), its
     table of contents rebuilt with page numbers read from a LibreOffice render
     (pages.py), and its document properties set to revision 1.1.

Usage: python build_rev1.1.py <docs/drop-tower-sop> <work-dir>
Needs lxml, Pillow, PyMuPDF and LibreOffice (soffice) on the PATH.
"""
import json
import os
import shutil
import subprocess
import sys
import zipfile

tools = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, tools)
from PIL import Image  # noqa: E402

from finalize import CP, DC, DCTERMS, do_accept, do_strip, load, rebuild_toc, save  # noqa: E402

sop, work = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.makedirs(work, exist_ok=True)
py = sys.executable


def pack(d, out):
    subprocess.run([py, "-I", f"{tools}/pack.py", d, out], check=True)


def render(docx):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", work, docx], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    return os.path.splitext(docx)[0] + ".pdf"


# 1. tracked copy
tracked = f"{work}/tracked"
shutil.rmtree(tracked, ignore_errors=True)
zipfile.ZipFile(f"{sop}/drop-tower-sop-rev1.0.docx").extractall(tracked)
fig = f"{work}/figure-h1.jpg"
Image.open(f"{sop}/wire-protector/render-labeled.png").convert("RGB").save(fig, quality=92)
subprocess.run([py, "-I", f"{tools}/plan_wire_protector.py", tracked, tools, fig], check=True)
pack(tracked, f"{work}/rev1.1-edits-tracked.docx")

# 2. clean copy
clean = f"{work}/clean"
shutil.rmtree(clean, ignore_errors=True)
shutil.copytree(tracked, clean)
do_accept(clean)
do_strip(clean)


def toc(pages):
    path = f"{clean}/word/document.xml"
    tree = load(path)
    heads = rebuild_toc(tree.getroot(), pages)
    save(tree, path)
    json.dump(heads, open(f"{work}/headings.json", "w"), indent=1)


toc({})
pages = {}
for attempt in range(3):
    pack(clean, f"{work}/rev1.1.docx")
    pdf = render(f"{work}/rev1.1.docx")
    subprocess.run([py, "-I", f"{tools}/pages.py", pdf, f"{work}/headings.json", f"{work}/pages.json"], check=True,
                   stdout=subprocess.DEVNULL)
    new = json.load(open(f"{work}/pages.json"))
    if new == pages:
        break
    pages = new
    toc(pages)
print("TOC page numbers settled after", attempt + 1, "render(s)")

cp = f"{clean}/docProps/core.xml"
ct = load(cp)
root = ct.getroot()
for ns, tag, val in ((DC, "title", "Drop Tower Standard Operating Procedure, revision 1.1"),
                     (DCTERMS, "modified", "2026-12-31T00:30:00Z")):
    el = root.find("{%s}%s" % (ns, tag))
    el.text = val
save(ct, cp)
pack(clean, f"{work}/rev1.1.docx")
render(f"{work}/rev1.1.docx")
print("wrote", f"{work}/rev1.1.docx", f"{work}/rev1.1.pdf", f"{work}/rev1.1-edits-tracked.docx")
