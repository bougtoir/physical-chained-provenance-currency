"""TiS package checks: anonymization, journal limits, APA citation
bidirectionality, OMML/no raw LaTeX, figure/table citation order."""
import json
import re
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
import build_docx as b  # noqa: E402
import build_front_matter_tis as fm  # noqa: E402

OUT = ROOT / "TIS_TRANSFER_SUBMISSION_FINAL"
MS = ROOT / "manuscript" / "manuscript_tis.md"
CANON = {k: v["display"] for k, v in json.loads((ROOT / "results" / "canonical_results.json").read_text()).items()}


@pytest.fixture(scope="module")
def xml(tmp_path_factory):
    out = tmp_path_factory.mktemp("tis") / "ms.docx"
    b.main("tis", out=out)
    return zipfile.ZipFile(out).read("word/document.xml").decode()


def text_of(xml):
    return "".join(re.findall(r"<(?:w|m):t[^>]*>([^<]*)</(?:w|m):t>", xml))


def body_and_refs():
    t = b.inject(MS.read_text(), CANON)
    body, refs = t.split("## References")
    return body, [r for r in refs.strip().split("\n\n") if r.strip()]


def test_anonymized(xml):
    vis = text_of(xml)
    for s in [fm.AUTHOR, fm.AFFIL, fm.REPO.partition("://")[2] or fm.REPO, "github.com", "TFSC"]:
        assert s not in vis, s


def test_abstract_keywords():
    t = b.inject(MS.read_text(), CANON)
    ab = t.split("## Abstract")[1].split("**Keywords")[0]
    assert len(re.sub(r"\\\(|\\\)", "", ab).split()) <= 250
    kw = t.split("**Keywords:**")[1].split("\n")[0].split(";")
    assert 1 <= len(kw) <= 7


def test_highlights():
    hl = fm.inject(fm.HIGHLIGHTS, fm.canon()).strip().splitlines()
    assert (OUT / "TIS_HIGHLIGHTS.txt").read_text().strip().splitlines() == hl
    assert 3 <= len(hl) <= 5
    assert all(len(h[2:]) <= 85 for h in hl)
    assert "{{" not in "".join(hl)


def test_genai_section_before_references():
    t = MS.read_text()
    g = t.index("## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process")
    assert g < t.index("## References")


def test_no_raw_latex_and_omml(xml):
    for pat in [r"\\mathrm", r"\\frac", r"\\\(", r"\\\[", r"_\{", r"\{\{"]:
        assert not re.findall(pat, xml), pat
    assert xml.count("<m:oMath>") > 100
    assert "docGrid" not in xml and "linePitch" not in xml
    wtext = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", xml))
    assert "**" not in wtext and "`" not in wtext and "| " not in wtext


def _ref_keys(refs):
    keys = set()
    for r in refs:
        m = re.match(r"([^,(]+?),.*?\((\d{4})\)", r)
        keys.add((m.group(1).strip(), m.group(2)))
    return keys


def _cites(body):
    cites = set()
    for grp in re.findall(r"\(([^()]*?\d{4})\)", body):
        for part in grp.split(";"):
            m = re.match(r"\s*([A-Z][^,&]*?)(?: et al\.| & [^,]+)?, (\d{4})$", part.strip())
            if m:
                cites.add((m.group(1).strip(), m.group(2)))
    for m in re.finditer(r"([A-Z][\w\-]+(?: [A-Z][\w\-]+)?)(?: et al\.| and [A-Z][\w\-]+)? \((\d{4})\)", body):
        cites.add((m.group(1).strip(), m.group(2)))
    return cites


def test_citations_bidirectional():
    body, refs = body_and_refs()
    keys = _ref_keys(refs)
    cites = _cites(body)
    cites = {c for c in cites if not c[0].startswith(("Data", "Origin"))}
    surn = {k for k in keys}
    missing_refs = {c for c in cites if c not in surn and not any(c[0].endswith(k[0]) and c[1] == k[1] for k in surn)}
    assert not missing_refs, missing_refs
    uncited = {k for k in keys if not any(c[1] == k[1] and c[0].endswith(k[0]) for c in cites)}
    assert not uncited, uncited


def test_references_alphabetical():
    _, refs = body_and_refs()
    names = [r.split(",")[0].lower() for r in refs]
    assert names == sorted(names)


def test_figures_tables_cited():
    body, _ = body_and_refs()
    for n in range(1, 11):
        assert re.search(rf"\bFig(?:ure)?\.?\s*{n}\b", body), n
    for n in range(1, 7):
        assert re.search(rf"\bTable\s*{n}\b", body), n
    for n in range(1, 11):
        assert (OUT / "figures" / f"Figure_{n}.png").exists()


def test_bundle_anonymized():
    ids = [i for i in (fm.AUTHOR, fm.AFFIL, fm.REPO.partition("://")[2] or fm.REPO)
           if not i.startswith("[")]
    with zipfile.ZipFile(OUT / "TIS_REPRODUCIBILITY_BUNDLE.zip") as z:
        for n in z.namelist():
            data = z.read(n)
            assert not any(i.encode() in data for i in ids), n
