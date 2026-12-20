"""Find the PDF page of each heading (from headings.json) and write pages.json."""
import json, re, sys
import pymupdf
pdf, heads_json, out = sys.argv[1], sys.argv[2], sys.argv[3]
doc = pymupdf.open(pdf)
heads = json.load(open(heads_json))
norm = lambda s: re.sub(r"\s+", " ", s).strip()
pages_text = [norm(p.get_text()) for p in doc]
lines = [[norm(l) for l in p.get_text().splitlines() if l.strip()] for p in doc]
toc_page = next(i for i, ls in enumerate(lines) if "Contents" in ls)
res, cur = {}, toc_page + 1
for lvl, h in heads:
    key = norm(h)[:40]
    found = None
    for i in range(cur, len(doc)):
        # heading may wrap: join consecutive lines
        ls = lines[i]
        joined = [ls[k] + " " + ls[k + 1] if k + 1 < len(ls) else ls[k] for k in range(len(ls))]
        if any(l.startswith(key) for l in ls) or any(j.startswith(key) for j in joined):
            found = i
            break
    if found is None:
        print("NOT FOUND:", h)
        continue
    res[h] = found + 1
    cur = found
json.dump(res, open(out, "w"), indent=1)
print("pages:", doc.page_count, "toc page:", toc_page + 1)
for lvl, h in heads:
    print(res.get(h), h)
