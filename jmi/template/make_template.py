#!/usr/bin/env python3
"""Build the JMI-template version of the tensegrity paper from jmi/manuscript.tex.

JMI (OAE Publishing) provides a LaTeX template, "Latex-texlive" on
https://www.oaepublish.com/jmi/manuscript_templates, downloaded on 2027-01-01 from
https://f.oaes.cc/files/tpl/jmi/LaTeX_Template_jmi.zip. Its class, bibliography style and
images are kept unchanged in jmi/template/oae/, with its sample file (template.tex). The
template is compiled with XeLaTeX (its own sample log), and this build runs XeLaTeX without
shell escape.

jmi/manuscript.tex stays the one place the text is edited. This script writes the template
version from it, with only these changes:
  * the template's preamble and front matter (\\documentsetup): title, authors, affiliation,
    correspondence (both corresponding authors, with e-mail and ORCID iD), and the fields the
    journal fills in (dates, editors, DOI, year, volume) left exactly as the template has them;
  * the template's headings: its class leaves sections unnumbered and its sample numbers them
    by hand ("1. Introduction", "2.1. Level 2 heading"); here LaTeX numbers them in that same
    form, so that every "Section~\\ref" still resolves;
  * keywords inside the abstract, as the template places them;
  * the template's reference style: natbib with oae.bst (BibTeX), superscript citations, and
    the generated .bbl pasted into the document in place of \\bibliography, as the template
    asks. The journal names are the ISO 4 abbreviations of references.bib (its shortjournal
    field), as in the current build. A tie or space before a citation is dropped, because the
    citations are superscripts;
  * references to the Supplementary Materials resolved to their numbers, read from
    jmi/supplementary.aux (so build the Supplementary Materials first, see jmi/README.md);
  * figures and the two \\input tables under flat file names (figure1.pdf, ...), the tables
    inlined;
  * TeX comments removed (they hold internal notes). The template's own files keep theirs.

Outputs, in jmi/template/:
  manuscript-jmi.tex        the generated source (do not edit; edit manuscript.tex)
  manuscript-jmi.pdf        the PDF to upload
  manuscript-jmi-latex.zip  the source to upload: manuscript.tex, manuscript.bbl,
                            references.bib, oae.cls, oae.bst, the template's four images and
                            the figures, all at the top level. It compiles by itself with
                            "xelatex manuscript" (twice), which the build checks in an empty
                            folder, comparing the text with manuscript-jmi.pdf.

Checks on every build: XeLaTeX and BibTeX errors; undefined references or citations; lines
more than 1 pt too wide; missing glyphs; the abstract, title and author list the same as in
manuscript.tex.

Usage, from the repository root, after building jmi/supplementary.pdf (see jmi/README.md):
    python3 jmi/template/make_template.py
Needs xelatex and bibtex (TeX Live), pdftotext and pdfinfo (poppler-utils).
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

TPL = Path(__file__).resolve().parent
JMI = TPL.parent
ROOT = JMI.parent
OAE = TPL / "oae"
SRC = JMI / "manuscript.tex"
NAME = "manuscript-jmi"
OUT_TEX = TPL / f"{NAME}.tex"
OUT_PDF = TPL / f"{NAME}.pdf"
OUT_ZIP = TPL / f"{NAME}-latex.zip"
TEMPLATE_FILES = ["oae.cls", "oae.bst", "oae-logo.jpg", "oae-copyright.jpg", "oae-qr-code.jpg",
                  "oae-updates.jpg"]

# Front matter in the template's form. The names, affiliation and e-mails are checked against
# manuscript.tex on every build, and the ORCID iDs against the submission form.
AUTHORS = [  # (name, marks before the affiliation number)
    ("Marcus E. Madsen", "*"),
    ("Audrey K. Christiansen", "*"),
    ("Jinkwan Han", "*"),
    ("Justin Bal", ""),
    ("Jeffrey R. Hill", r"\dag,\ddag"),
    ("Sterling G. Baird", r"\dag,\ddag"),
]
AFFIL = "Department of Mechanical Engineering, Brigham Young University, Provo, UT 84602, USA"
CORRESPONDING = [  # (name, e-mail, ORCID iD)
    ("Jeffrey R. Hill", "jeff.hill@byu.edu", "0000-0001-8427-0494"),
    ("Sterling G. Baird", "sterling.baird@byu.edu", "0000-0002-4491-6876"),
]

# The fields the journal fills in, exactly as the template's sample has them.
JOURNAL_FIELDS = r"""  journal           = {Journal of  \\ Materials Informatics},
  short-journal     = {J. Mater. Inf.},
  how-to-cite       = {},
  received          = {date month year},
  first-decision    = {},
  revised           = {},
  accepted          = {},
  published         = {},
  academic-editor   = {},
  copy-editor       = {},
  production-editor = {},
  doi               = {10.20517/jmi.xxxx.xx},
  year              = {\textbf{2025}},
  volume            = {\textit{5}},
  end-page          = {xx},"""


def die(msg):
    sys.exit(f"make_template: {msg}")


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


def between(text, start, end):
    i = text.find(start)
    j = text.find(end, i + len(start))
    if i < 0 or j < 0:
        die(f"could not find '{start[:40]}' ... '{end[:40]}' in manuscript.tex")
    return text[i:j + len(end)]


def plain(tex):
    s = tex.replace("\\%", "%").replace("'", "\u2019").replace("~", " ")
    return " ".join(s.split())


def si_labels():
    aux = JMI / "supplementary.aux"
    if not aux.exists():
        die("jmi/supplementary.aux is missing; build the Supplementary Materials first")
    labels = {}
    for m in re.finditer(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", aux.read_text(encoding="utf-8")):
        labels[m.group(1)] = m.group(2)
    return labels


def convert_bib(dst):
    """references.bib for BibTeX and oae.bst: the journal field takes the ISO 4 abbreviation
    (shortjournal), which the current build prints; every other field is unchanged, and the
    comment lines are dropped."""
    bib = (JMI / "references.bib").read_text(encoding="utf-8")
    out, n = [], 0
    for entry in re.split(r"(?m)^(?=@)", bib):
        sj = re.search(r"(?m)^\s*shortjournal\s*=\s*\{(.*)\},\s*$", entry)
        if sj:
            entry, k = re.subn(r"(?m)^(\s*)journal(\s*)=\s*\{.*\},\s*$",
                               lambda m: f"{m.group(1)}journal{m.group(2)}= {{{sj.group(1)}}},",
                               entry, count=1)
            n += k
            entry = re.sub(r"(?m)^\s*shortjournal\s*=.*\n", "", entry)
        out.append(entry)
    # Comment lines hold internal notes; BibTeX ignores them, so the zipped copy drops them.
    text = "".join(l for l in "".join(out).splitlines(keepends=True)
                   if not l.lstrip().startswith("%"))
    dst.write_text(re.sub(r"\n{3,}", "\n\n", text).lstrip("\n"), encoding="utf-8")
    return n


def front_matter(src):
    title = between(src, r"\title{", "}\n\\author").removeprefix(r"\title{").removesuffix(
        "}\n\\author")
    author_block = between(src, r"\author{", r"\date{}")
    note_block = between(src, r"\footnotetext{", r"\endgroup")
    for name, _ in AUTHORS:
        words = name.split()
        if not all(w in author_block for w in words):
            die(f"author {name} not found in manuscript.tex's \\author block")
    if " ".join(AFFIL.split()) not in " ".join(author_block.split()):
        die("the affiliation differs from manuscript.tex")
    form = (JMI / "submission" / "submission-form.md").read_text(encoding="utf-8")
    for name, mail, orcid in CORRESPONDING:
        if mail not in note_block:
            die(f"{mail} is not in manuscript.tex's corresponding-author note")
        if orcid not in form:
            die(f"ORCID {orcid} for {name} is not in submission-form.md")
    authors = ",\n".join(
        f"    author{i} = {{\n      name         = {{{n}"
        + (f"\\textsuperscript{{{mk},}}" if mk else "")
        + "},\n      affiliations = {affil1},\n    }"
        for i, (n, mk) in enumerate(AUTHORS, 1))
    corr = "; ".join(f"Dr. {n}, {AFFIL}. E-mail: \\email{{{m}}}; ORCID: {o}"
                     for n, m, o in CORRESPONDING)
    short = AUTHORS[0][0].split()[-1]
    return (f"\\documentsetup{{\n  title = {{{' '.join(title.split())}}},\n"
            f"  authors = {{\n{authors},\n  }},\n"
            f"  affiliations = {{\n    affil1 = {{\n      {AFFIL}.\n    }},\n  }},\n"
            f"  correspondence-to = {{\n    {corr}\n  }},\n"
            f"  short-author      = {{{short} \\textit{{et al}}.}},\n"
            f"{JOURNAL_FIELDS}\n}}\n")


def preamble(src):
    """The template's preamble, with the packages and settings the text needs."""
    keep = []
    for line in [r"\sisetup{range-phrase = { to }, range-units = single}",
                 r"\DeclareSIUnit[number-unit-product = {}]{\percent}{\%}",
                 r"\hyphenation{materials Materials}",
                 r"\allowdisplaybreaks",
                 r"\setlength{\emergencystretch}{3em}",
                 r"\definecolor{toconfirm}{RGB}{142,68,173}",
                 r"\newcommand{\confirm}[1]{\textcolor{toconfirm}{#1}}"]:
        if line not in src:
            die(f"'{line}' is no longer in manuscript.tex's preamble; update make_template.py")
        keep.append(line)
    repo = re.search(r"\\newcommand\{\\repo\}\{[^}]*\}", src)
    meta = between(src, r"\hypersetup{%", "\n}\n")
    if not repo:
        die("no \\repo in manuscript.tex")
    return "\n".join([
        r"\documentclass[type=submission,name=JMI]{oae}",
        "",
        r"\usepackage{siunitx}",
        r"\usepackage{booktabs}",
        r"\usepackage{longtable}",
        r"\usepackage{xcolor}",
        *keep,
        # The class groups digits with a comma from four digits on, which siunitx also
        # applies after the decimal point (1.0530 would print as 1.053,0) and which would
        # print 1861 as 1,861 next to a plain 2394. Numbers print as written instead.
        r"\sisetup{group-digits = none}",
        repo.group(0),
        "",
        r"\makeatletter",
        r"\setcounter{secnumdepth}{3}",
        r"\renewcommand\@seccntformat[1]{\csname the#1\endcsname.\ }",
        r"\makeatother",
        "",
        front_matter(src),
        r"\usepackage{hyperref}",
        meta,
        "",
    ])


def build_tex(labels, fig_names, bbl=None):
    src = SRC.read_text(encoding="utf-8")
    body = between(src, r"\begin{document}", r"\end{document}")
    # Keywords inside the abstract, as the template places them.
    body = replace_once(body, "\\medskip\n\\noindent\\textbf{Keywords:}", "\\paragraph{Keywords:}")
    # Supplementary Materials: numbers from supplementary.aux.
    def si(m):
        key = m.group(1)
        if key not in labels:
            die(f"Supplementary label {key} not in supplementary.aux")
        return labels[key]
    body = re.sub(r"\\siref\{([^}]*)\}", si, body)
    body = re.sub(r"\\ref\{si-([^}]*)\}", si, body)
    # Flat figure names.
    for old, new in fig_names.items():
        body = replace_once(body, "{" + old + "}", "{" + new + "}")
    # The two tables, inlined.
    def inline(m):
        path = (JMI / (m.group(1) + ".tex")).resolve()
        return strip_comments(path.read_text(encoding="utf-8")).strip("\n")
    body = re.sub(r"\\input\{(\.\./manuscript/tables/[^}]*)\}", inline, body)
    # Citations are superscripts in the template's style: no tie or space before them.
    body = re.sub(r"(?<=\S)(?:[ \t~]|\n(?![ \t]*\n))+(?=\\citep?\{)", "", body)
    # References: BibTeX with oae.bst, then the .bbl pasted in, as the template asks.
    refs = "\\bibliographystyle{oae}\n" + (bbl.strip("\n") if bbl else "\\bibliography{references}")
    body = replace_once(body, r"\printbibliography[title=References]", refs)
    return strip_comments(preamble(src) + "\n" + body + "\n"), src


def figures(src):
    """Figure paths in manuscript.tex, in order, with flat names figure1, figure2, ..."""
    paths = re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]*)\}", src)
    names = {}
    for i, p in enumerate(paths, 1):
        for base in (JMI, ROOT):
            f = base / p
            if f.exists():
                names[p] = (f, f"figure{i}{f.suffix}")
                break
        else:
            die(f"figure {p} not found")
    return names


def run(cmd, cwd, log):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    (cwd / log).write_text(r.stdout + r.stderr, encoding="utf-8")
    if r.returncode:
        die(f"{' '.join(cmd)} failed; see {cwd / log}")


XELATEX = ["xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
           "manuscript.tex"]


def compile_in(d, runs=3):
    for _ in range(runs):
        run(XELATEX, d, "xelatex.out")


def checks(d, src):
    problems = []
    log = (d / "manuscript.log").read_text(encoding="utf-8", errors="replace")
    for pat, what in [(r"LaTeX Warning: Reference .* undefined", "undefined reference"),
                      (r"LaTeX Warning: Citation .* undefined", "undefined citation"),
                      (r"There were undefined references", "undefined references"),
                      (r"Label\(s\) may have changed", "labels not settled"),
                      (r"Missing character", "missing glyph")]:
        for m in re.finditer(pat + r".*", log):
            problems.append(f"{what}: {m.group(0)[:100]}")
    over = []
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*lines? (\d+)", log):
        over.append(f"{m.group(1)} pt at line {m.group(2)}")
        if float(m.group(1)) > 1:
            problems.append(f"overfull line, {m.group(1)} pt at line {m.group(2)}")
    info = subprocess.run(["pdfinfo", str(d / "manuscript.pdf")], capture_output=True,
                          text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    return problems, over, pages


def pdftext(pdf):
    return subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout


def main():
    src = SRC.read_text(encoding="utf-8")
    labels = si_labels()
    figs = figures(src)
    fig_names = {p: n for p, (f, n) in figs.items()}
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / "build"
        d.mkdir()
        for f in TEMPLATE_FILES:
            shutil.copy2(OAE / f, d / f)
        for p, (f, n) in figs.items():
            shutil.copy2(f, d / n)
        nj = convert_bib(d / "references.bib")
        # Pass 1: BibTeX writes the .bbl.
        tex, _ = build_tex(labels, fig_names)
        (d / "manuscript.tex").write_text(tex, encoding="utf-8")
        run(XELATEX, d, "xelatex.out")
        run(["bibtex", "manuscript"], d, "bibtex.out")
        blg = (d / "manuscript.blg").read_text(encoding="utf-8", errors="replace")
        if re.search(r"error message", blg):
            die("bibtex reported errors; see manuscript.blg")
        warnings = re.findall(r"Warning--.*", blg)
        bbl = (d / "manuscript.bbl").read_text(encoding="utf-8")
        # Pass 2: the .bbl pasted in, as the template asks.
        tex, _ = build_tex(labels, fig_names, bbl)
        head = ("% manuscript.tex: the JMI-template version of the paper, generated from\n"
                "% jmi/manuscript.tex by jmi/template/make_template.py.\n")
        (d / "manuscript.tex").write_text(tex, encoding="utf-8")
        for f in ["manuscript.aux", "manuscript.out"]:
            if (d / f).exists():
                (d / f).unlink()
        compile_in(d)
        problems, over, pages = checks(d, src)
        shutil.copy2(d / "manuscript.pdf", OUT_PDF)
        OUT_TEX.write_text(head + tex, encoding="utf-8")
        # The zip: flat names, fixed timestamps, in a fixed order.
        members = (["manuscript.tex", "manuscript.bbl", "references.bib"] + TEMPLATE_FILES
                   + sorted(fig_names.values(), key=lambda s: int(re.search(r"\d+", s).group())))
        with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as z:
            for m in members:
                zi = zipfile.ZipInfo(m, date_time=(2027, 1, 1, 0, 0, 0))
                zi.compress_type = zipfile.ZIP_DEFLATED
                zi.external_attr = 0o644 << 16
                z.writestr(zi, (d / m).read_bytes())
        # Clean room: unzip into an empty folder, compile, and compare the text.
        c = Path(tmp) / "clean"
        c.mkdir()
        with zipfile.ZipFile(OUT_ZIP) as z:
            z.extractall(c)
        compile_in(c, runs=2)
        cprob, _, cpages = checks(c, src)
        if cprob:
            problems += [f"clean-room build: {p}" for p in cprob]
        if pdftext(c / "manuscript.pdf") != pdftext(OUT_PDF):
            problems.append("the clean-room PDF's text differs from manuscript-jmi.pdf")
    print(f"make_template: {OUT_PDF.relative_to(ROOT)}: {pages} pages; "
          f"clean-room build of {OUT_ZIP.name}: {cpages} pages, same text")
    print(f"  {len(figs)} figures; {nj} journal names abbreviated; "
          f"{len(bbl.split(chr(92) + 'bibitem')) - 1} references")
    for w in warnings:
        print(f"  bibtex: {w}")
    for o in over:
        print(f"  overfull: {o}")
    n_confirm = len(re.findall(r"\\confirm\{", strip_comments(src)))
    if n_confirm:
        print(f"  note: {n_confirm} violet drafts (\\confirm) remain")
    if problems:
        die("; ".join(problems))
    print("  checks passed")


if __name__ == "__main__":
    main()
