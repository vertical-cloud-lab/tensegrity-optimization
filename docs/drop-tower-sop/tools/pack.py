"""Zip an unpacked .docx directory back into a .docx.
Usage: python pack.py <dir> <out.docx>"""
import os
import sys
import zipfile

src, out = sys.argv[1], sys.argv[2]
names = []
for base, _, files in os.walk(src):
    for f in files:
        full = os.path.join(base, f)
        names.append(os.path.relpath(full, src))
names.sort(key=lambda n: (n != "[Content_Types].xml", not n.startswith("_rels"), n))
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for n in names:
        z.write(os.path.join(src, n), n)
print("wrote", out, len(names), "parts")
