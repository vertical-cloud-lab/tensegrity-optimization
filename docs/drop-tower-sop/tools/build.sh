#!/bin/bash
# pack the edited docx, make an all-accepted copy, render both to PDF, extract text
set -e
V=/tmp/sop-venv/bin/python
OUT=/tmp/sop-out
mkdir -p $OUT
$V -I /tmp/sop-tools/pack.py /tmp/sop-run $OUT/review.docx
rm -rf /tmp/sop-acc && cp -r /tmp/sop-run /tmp/sop-acc
$V -I /tmp/sop-tools/accept.py /tmp/sop-acc
$V -I /tmp/sop-tools/pack.py /tmp/sop-acc $OUT/clean.docx
rm -f $OUT/review.pdf $OUT/clean.pdf
timeout 400 soffice --headless --convert-to pdf --outdir $OUT $OUT/review.docx $OUT/clean.docx > $OUT/lo.log 2>&1
$V -I - <<'PY'
import pymupdf, docx
for name in ("review", "clean"):
    d = pymupdf.open(f"/tmp/sop-out/{name}.pdf")
    open(f"/tmp/sop-out/{name}.txt", "w").write("".join("\n=====PAGE %d=====\n" % (i + 1) + p.get_text() for i, p in enumerate(d)))
    print(name, "pages", d.page_count, "docx paragraphs", len(docx.Document(f"/tmp/sop-out/{name}.docx").paragraphs))
PY
