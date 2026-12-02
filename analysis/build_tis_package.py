#!/usr/bin/env python3
"""Assemble TIS_TRANSFER_SUBMISSION_FINAL: separate figure files, editable
tables (DOCX), editable PPTX (one figure/table per slide), anonymized
reproducibility bundle, and the final package ZIP.

Run after build_docx.py --journal tis and build_front_matter_tis.py.
"""
import csv
import hashlib
import re
import shutil
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt

import build_docx as b

ROOT = b.ROOT
OUT = ROOT / "TIS_TRANSFER_SUBMISSION_FINAL"
MS = ROOT / "manuscript" / "manuscript_tis.md"
BUNDLE_DIRS = ["analysis", "scripts", "tests", "manuscript", "results", "tables", "figures"]
BUNDLE_FILES = ["LICENSE", "Makefile", "README.md", "requirements.txt", "data/acquisition_ledger.csv"]
PROCESSED_EXCLUDE = {"sample_concentrations.csv"}
TEXT_SUFFIXES = {".py", ".md", ".txt", ".csv", ".json", "", ".cfg", ".toml"}

LATEX_TXT = [(r"\(", ""), (r"\)", ""), (r"\mathrm{CRT}_{0.5}", "CRT0.5"),
             (r"d_{\mathrm{eff}}", "d_eff"), (r"c_{\mathrm{syn}}", "c_syn"),
             (r"\Delta", "Δ"), (r"\sigma", "σ"), (r"\le", "≤"), (r"\approx", "≈"),
             (r"\to", "→"), ("**", "")]


def plain(s):
    for a, z in LATEX_TXT:
        s = s.replace(a, z)
    return s


def table5():
    text = b.inject(MS.read_text(), b.load_canonical())
    m = re.search(r"\*\*Table 5\.\*\*([^\n]*)\n\n((?:\|.*\n)+)", text)
    rows = [[c.strip() for c in ln.strip("|").split("|")]
            for ln in m.group(2).strip().splitlines()
            if not re.match(r"^\|[\s\-|]+\|$", ln)]
    return "Table 5." + m.group(1), rows


def all_tables():
    canon = b.load_canonical()
    out = []
    for n in [1, 2, 3, 4]:
        fn, cap = b.TABLE_FILES[n]
        out.append((n, b.inject(cap, canon), b.fmt_csv_table(b.TBL / fn)))
    cap5, rows5 = table5()
    out.append((5, cap5, rows5))
    fn, cap = b.TABLE_FILES[6]
    out.append((6, b.inject(cap, canon), b.fmt_csv_table(b.TBL / fn)))
    return out


def figures():
    canon = b.load_canonical()
    figdir = OUT / "figures"
    figdir.mkdir(parents=True, exist_ok=True)
    res = []
    for n in range(1, 11):
        src = next(b.FIG.glob(f"fig{n}_*.png"))
        dst = figdir / f"Figure_{n}.png"
        shutil.copy2(src, dst)
        res.append((n, dst, b.inject(b.FIG_CAPTIONS[n], canon)))
    (figdir / "FIGURE_CAPTIONS.txt").write_text("\n\n".join(c for _, _, c in res) + "\n")
    return res


def tables_docx(tables):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = b.FONT
    st.font.size = Pt(12)
    for n, cap, rows in tables:
        p = doc.add_paragraph()
        b.add_rich(p, cap, size=10)
        b.add_table(doc, rows)
        doc.add_paragraph()
    for sect in doc.sections:
        for dg in sect._sectPr.findall(qn("w:docGrid")):
            sect._sectPr.remove(dg)
    doc.save(OUT / "TIS_TABLES_EDITABLE.docx")


def pptx(figs, tables):
    prs = Presentation()
    prs.slide_width, prs.slide_height = PInches(13.333), PInches(7.5)
    blank = prs.slide_layouts[6]

    def header(slide, title, cap):
        tb = slide.shapes.add_textbox(PInches(0.4), PInches(0.2), PInches(12.5), PInches(0.6))
        tb.text_frame.text = title
        tb.text_frame.paragraphs[0].runs[0].font.size = PPt(24)
        tb.text_frame.paragraphs[0].runs[0].font.bold = True
        cb = slide.shapes.add_textbox(PInches(0.4), PInches(6.35), PInches(12.5), PInches(1.0))
        cb.text_frame.word_wrap = True
        cb.text_frame.text = cap
        cb.text_frame.paragraphs[0].runs[0].font.size = PPt(12)

    for n, path, cap in figs:
        s = prs.slides.add_slide(blank)
        header(s, f"Figure {n}", cap)
        pic = s.shapes.add_picture(str(path), PInches(0), PInches(0.9), height=PInches(5.3))
        max_w = PInches(12.5)
        if pic.width > max_w:
            pic.height = int(pic.height * max_w / pic.width)
            pic.width = max_w
        pic.left = int((prs.slide_width - pic.width) / 2)
    for n, cap, rows in tables:
        s = prs.slides.add_slide(blank)
        header(s, f"Table {n}", plain(cap))
        nr, nc = len(rows), max(len(r) for r in rows)
        shp = s.shapes.add_table(nr, nc, PInches(0.4), PInches(0.9), PInches(12.5), PInches(0.3 * nr))
        for i, r in enumerate(rows):
            for j in range(nc):
                cell = shp.table.cell(i, j)
                cell.text = plain(r[j]) if j < len(r) else ""
                for para in cell.text_frame.paragraphs:
                    for run in para.runs:
                        run.font.size = PPt(11 if nr < 10 else 9)
    prs.save(OUT / "TIS_FIGURES_TABLES_EDITABLE.pptx")


README_REPRO = """# Reproducibility bundle — authentication-institution transitions under technological change

Companion code and data pipeline for the anonymized manuscript
"{title}".

## 1. System requirements

Python 3.10+, packages pinned in `requirements.txt`.

Author names, affiliation and the repository URL are replaced by
placeholders in this review copy.

## 2. Exact reproduction command

    pip install -r requirements.txt
    make all        # data -> sims -> figures -> tables
    make test       # unit and document-build tests

`make all` re-downloads the public UCLA iron-meteorite datasets from the
Astromaterials Data Repository listed (DOIs, SHA-256) in
`data/acquisition_ledger.csv`; raw downloads are not redistributed here.

## 3. Outputs

- `data/processed/sim_*.csv` — simulation outputs (fixed seed)
- `figures/fig*.png` — Figures 1–10
- `tables/*.csv` — Tables 1–4 and 6 (Table 5 is in the manuscript text)
- `results/canonical_results.json` — every number quoted in the
  manuscript, highlights and cover letter, with its source file
"""


def anonymizer():
    import build_front_matter_tis as fm
    subs = [(fm.REPO, "[repository URL withheld for review]"),
            (fm.REPO.partition("://")[2], "[repository URL withheld for review]"),
            (fm.AFFIL, "[Affiliation]"), (fm.AUTHOR, "[Author]")]
    subs = [(a, z) for a, z in subs if a and a != z]

    def anon(data):
        for a, z in subs:
            data = data.replace(a, z)
        assert not any(a in data for a, _ in subs)
        return data
    return anon


def bundle():
    anon = anonymizer()
    zpath = OUT / "TIS_REPRODUCIBILITY_BUNDLE.zip"
    base = "physical-chained-provenance-currency"
    title = MS.read_text().splitlines()[0].lstrip("# ").strip()
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{base}/README_REPRODUCTION.md", README_REPRO.format(title=title))
        files = [ROOT / f for f in BUNDLE_FILES]
        for d in BUNDLE_DIRS:
            files += [p for p in sorted((ROOT / d).rglob("*"))
                      if p.is_file() and "__pycache__" not in p.parts]
        files += [p for p in sorted((ROOT / "data" / "processed").glob("*"))
                  if p.name not in PROCESSED_EXCLUDE]
        for p in files:
            arc = f"{base}/{p.relative_to(ROOT)}"
            if p.suffix in TEXT_SUFFIXES:
                z.writestr(arc, anon(p.read_text()))
            else:
                z.write(p, arc)
    return zpath


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def final_zip():
    for name in ["TIS_CURRENT_JOURNAL_REQUIREMENTS.md", "TIS_CITATION_NEIGHBORHOOD.md",
                 "TIS_SEMANTIC_CONSISTENCY_AUDIT.md", "TIS_HOSTILE_REVIEW.md",
                 "TIS_FINAL_GATE.md"]:
        src = ROOT / "docs" / name
        if src.exists():
            shutil.copy2(src, OUT / name)
    files = sorted(p for p in OUT.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt")
    (OUT / "SHA256SUMS.txt").write_text(
        "".join(f"{sha(p)}  {p.relative_to(OUT)}\n" for p in files))
    zpath = ROOT / "TIS_TRANSFER_SUBMISSION_FINAL.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(OUT.rglob("*")):
            if p.is_file():
                z.write(p, f"TIS_TRANSFER_SUBMISSION_FINAL/{p.relative_to(OUT)}")
    print("package", zpath.name, sha(zpath))


def main():
    figs = figures()
    tables = all_tables()
    tables_docx(tables)
    pptx(figs, tables)
    print("bundle", bundle().name)
    final_zip()


if __name__ == "__main__":
    main()
