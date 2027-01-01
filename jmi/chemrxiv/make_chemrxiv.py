#!/usr/bin/env python3
"""Build the ChemRxiv preprint of the tensegrity paper from the JMI source, jmi/manuscript.tex.

ChemRxiv posts the PDF exactly as uploaded, so this version is a plain one-column PDF with no
journal template or logo. jmi/manuscript.tex is already a plain article class with nothing of
the journal's layout, so the preprint keeps its text, figures, tables and references, with only
these changes:
  * paths are relative to jmi/chemrxiv/ (figures, the two \\input tables, the bibliography, and
    the Supplementary Materials' labels, read from jmi/supplementary.aux);
  * links into the Supplementary Materials still point to supplementary.pdf, the name the file
    is uploaded under;
  * the Copyright declaration also states the preprint's license, CC BY 4.0;
  * TeX comments are removed (they hold internal notes).
None of the text is kept here, so this version has nothing of its own to keep up to date:
rebuild it after any change to the paper.

Violet text (\\confirm{...}) marks drafts that the authors still have to confirm. The build
reports how many remain; the preprint should not be posted while any remain.

Checks on every build: pdflatex or biber errors; undefined references or citations; lines
more than 3 pt too wide; the journal's name anywhere in the text; Type 3 fonts other than
those of the matplotlib figures (reported); images below 300 ppi as placed (ChemRxiv recommends
at least 300 dpi; reported, not fatal); and the title and abstract in CHEMRXIV-SUBMISSION.md the
same as in manuscript.tex.

Usage, from the repository root, after building jmi/supplementary.pdf and jmi/manuscript.pdf
(so that jmi/supplementary.aux is current; see jmi/README.md):
    python3 jmi/chemrxiv/make_chemrxiv.py
Needs pdflatex and biber (TeX Live), pdftotext, pdffonts and pdfimages (poppler-utils).
"""
import re
import subprocess
import sys
from pathlib import Path

CHX = Path(__file__).resolve().parent
JMI = CHX.parent
NAME = "tensegrity-chemrxiv"
SRC = JMI / "manuscript.tex"
OUT_TEX = CHX / f"{NAME}.tex"
OUT_PDF = CHX / f"{NAME}.pdf"
GUIDE = CHX / "CHEMRXIV-SUBMISSION.md"
MIN_PPI = 300


def die(msg):
    sys.exit(f"make_chemrxiv: {msg}")


def strip_comments(text):
    """Drop comment lines and trailing comments, keeping every escaped \\% and an unescaped %
    that ends a line right after text (it suppresses the line-end space)."""
    out = []
    for line in text.split("\n"):
        if re.match(r"^\s*%", line):
            continue
        bs = 0
        for i, c in enumerate(line):
            if c == "%" and bs % 2 == 0:
                line = line[:i].rstrip() if i and line[i - 1] in " \t" else line[:i + 1]
                break
            bs = bs + 1 if c == "\\" else 0
        out.append(line)
    return "\n".join(out)


def replace_once(text, old, new):
    n = text.count(old)
    if n != 1:
        die(f"expected one '{old[:60]}' in manuscript.tex, found {n}")
    return text.replace(old, new)


def plain(tex):
    """The abstract or title as the form takes it: TeX removed, one line."""
    s = re.sub(r"\\url\{([^}]*)\}", r"\1", tex)
    s = s.replace("\\%", "%").replace("'", "\u2019").replace("~", " ")
    return " ".join(s.split())


def abstract_of(tex):
    m = re.search(r"\\begin\{abstract\}(.*?)\\medskip", tex, flags=re.S)
    if not m:
        die("no abstract found in manuscript.tex")
    return plain(m.group(1))


def title_of(tex):
    m = re.search(r"\\title\{(.*?)\}\n\\author", tex, flags=re.S)
    if not m:
        die("no title found in manuscript.tex")
    return plain(m.group(1))


def guide_block(heading):
    """The text in the first ``` block after a heading line that starts with `heading`."""
    g = GUIDE.read_text(encoding="utf-8")
    m = re.search(r"^\*\*" + re.escape(heading) + r".*?```\n(.*?)\n```", g, flags=re.S | re.M)
    if not m:
        die(f"no '{heading}' block in {GUIDE.name}")
    return " ".join(m.group(1).split())


def build_tex():
    src = SRC.read_text(encoding="utf-8")
    t = src
    t = replace_once(t, r"\graphicspath{{./}{../}}", r"\graphicspath{{../}{../../}}")
    t = replace_once(t, r"\addbibresource{references.bib}", r"\addbibresource{../references.bib}")
    t = replace_once(t, r"\externaldocument[si-]{supplementary}",
                     r"\externaldocument[si-]{../supplementary}[supplementary.pdf]")
    t = t.replace(r"\input{../manuscript/tables/", r"\input{../../manuscript/tables/")
    t = replace_once(t, r"\copyright{} The Author(s) 2026.",
                     r"\copyright{} The Author(s) 2026. This preprint is posted under the"
                     "\nCreative Commons Attribution 4.0 International license (CC BY 4.0).")
    t = strip_comments(t)
    head = ("% tensegrity-chemrxiv.tex: the ChemRxiv preprint, generated from jmi/manuscript.tex\n"
            "% by jmi/chemrxiv/make_chemrxiv.py. Do not edit; edit manuscript.tex and rebuild.\n")
    OUT_TEX.write_text(head + t.lstrip("\n"), encoding="utf-8")
    return src


def run(cmd, log):
    r = subprocess.run(cmd, cwd=CHX, capture_output=True, text=True)
    (CHX / log).write_text(r.stdout + r.stderr, encoding="utf-8")
    if r.returncode:
        die(f"{' '.join(cmd)} failed; see jmi/chemrxiv/{log}")


def compile_pdf():
    if not (JMI / "supplementary.aux").exists():
        die("jmi/supplementary.aux is missing; build the Supplementary Materials first")
    pdflatex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{NAME}.tex"]
    run(pdflatex, f"{NAME}.pdflatex.log")
    run(["biber", NAME], f"{NAME}.biber.log")
    for _ in range(2):
        run(pdflatex, f"{NAME}.pdflatex.log")


def checks(src):
    problems, notes = [], []
    log = (CHX / f"{NAME}.log").read_text(encoding="utf-8", errors="replace")
    for pat, what in [(r"LaTeX Warning: Reference .* undefined", "undefined reference"),
                      (r"LaTeX Warning: Citation .* undefined", "undefined citation"),
                      (r"There were undefined references", "undefined references"),
                      (r"Please \(re\)run Biber", "biber rerun needed")]:
        if re.search(pat, log):
            problems.append(what)
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log):
        if float(m.group(1)) > 3:
            problems.append(f"overfull line, {m.group(1)} pt")
    text = subprocess.run(["pdftotext", str(OUT_PDF), "-"], capture_output=True, text=True).stdout
    for bad in ["Journal of Materials Informatics", "JMI"]:
        if bad in text:
            problems.append(f"'{bad}' in the text")
    fonts = subprocess.run(["pdffonts", str(OUT_PDF)], capture_output=True, text=True).stdout
    t3 = sorted({l.split()[0] for l in fonts.splitlines()[2:] if " Type 3 " in l})
    fig = [f for f in t3 if re.search(r"\+(STIXGeneral|DejaVu)", f)]
    if fig:
        notes.append(f"{len(fig)} Type 3 fonts from the matplotlib figures (STIX, DejaVu); "
                     "the text itself is in Latin Modern")
    if len(fig) < len(t3):
        problems.append(f"Type 3 fonts outside the figures: {', '.join(set(t3) - set(fig))}")
    imgs = subprocess.run(["pdfimages", "-list", str(OUT_PDF)], capture_output=True,
                          text=True).stdout.splitlines()[2:]
    low = []
    for l in imgs:
        f = l.split()
        if len(f) > 13 and f[2] == "image":
            ppi = min(float(f[12]), float(f[13]))
            if ppi < MIN_PPI:
                low.append(f"page {f[0]}: {ppi:.0f} ppi")
    if low:
        notes.append(f"{len(low)} images below {MIN_PPI} ppi as placed ({'; '.join(low)})")
    if guide_block("Title") != title_of(src):
        problems.append("the title in CHEMRXIV-SUBMISSION.md differs from manuscript.tex")
    if guide_block("Abstract") != abstract_of(src):
        problems.append("the abstract in CHEMRXIV-SUBMISSION.md differs from manuscript.tex")
    n_confirm = len(re.findall(r"\\confirm\{", src))
    if n_confirm:
        notes.append(f"{n_confirm} violet drafts (\\confirm) remain; do not post until they are resolved")
    pages = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(OUT_PDF)],
                      capture_output=True, text=True).stdout).group(1)
    words = len(abstract_of(src).split())
    return problems, notes, pages, words


def clean():
    for ext in ["aux", "bbl", "bcf", "blg", "log", "out", "run.xml", "pdflatex.log", "biber.log"]:
        p = CHX / f"{NAME}.{ext}"
        if p.exists():
            p.unlink()


def main():
    src = build_tex()
    compile_pdf()
    problems, notes, pages, words = checks(src)
    clean()
    print(f"make_chemrxiv: {OUT_PDF.relative_to(JMI.parent)}: {pages} pages; abstract {words} words")
    for n in notes:
        print(f"  note: {n}")
    if problems:
        die("; ".join(problems))
    print("  checks passed")


if __name__ == "__main__":
    main()
