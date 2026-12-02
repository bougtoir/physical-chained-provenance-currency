#!/usr/bin/env python3
"""TiS front matter: cover letter, highlights, title page (non-anonymized).

Technology in Society runs double-anonymized review, so identifying
information (author, affiliation, CRediT, repository link, biography) lives
only in the title page; the anonymized manuscript is built by
``build_docx.py --journal tis``. All analysis-derived numbers are injected
from results/canonical_results.json.
"""
import re

from docx.enum.text import WD_ALIGN_PARAGRAPH

from build_front_matter import ROOT, build_docx, canon, inject, set_run

OUTDIR = ROOT / "TIS_TRANSFER_SUBMISSION_FINAL"
MS = ROOT / "manuscript" / "manuscript_tis.md"
REPO = "https://github.com/bougtoir/physical-chained-provenance-currency"
AUTHOR = "Tatsuki Onishi"
AFFIL = "Shiga University, Data Science and AI Innovation Research Promotion Center (DSAI)"


def title():
    return MS.read_text().splitlines()[0].lstrip("# ").strip()


COVER_MD = """Dear Editors,

I submit "{title}" for consideration in *Technology in Society*. The manuscript was first submitted to *Technological Forecasting and Social Change*, whose editorial team declined it without external review on scope grounds and suggested *Technology in Society* as a more suitable venue. I have revised the framing for this journal; the model, data and results are unchanged.

The paper asks how technological change alters the viability of institutions that depend on costly physical authentication — currencies, certificates of origin, credentials, tamper-evident seals — and what happens when societies must adapt, switch architectures or abandon them. Such institutions rest on a cost asymmetry: authorized updating must be cheaper than adversarial reconstruction, and verification must remain affordable for ordinary users. Technological progress moves each side of that asymmetry at its own rate. The contribution is to treat authentication as institutional infrastructure whose viability is technology-dependent, and to show that technological change can alter which authentication architecture is socially and economically viable, not only how secure an incumbent remains.

Method. Four authentication architectures compete along technology trajectories in a normalized cost space, and an issuer chooses among them under switching costs. A physical-provenance currency serves as an extreme computational test case, calibrated on {n_samples} measured iron-meteorite fingerprints; it is not presented as a policy proposal, and no social adoption is claimed.

Results. Under symmetric progress the optimal sequence is fixed → rotating → exit, and adaptive switching extends viability by {viability_ext_T1_pct}% of the horizon. Lineage-preserving authentication is optimal only for a {T2_r3_steps}-step window under attacker-favoring progress; adaptation adds nothing under defender-favoring progress and is dominated by early exit under attacker-favoring progress. Inheriting predecessor bulk material adds no security once the final state can be synthesized: physical inheritance is not automatically institutional memory. The {n_elements} raw markers collapse to about {d_eff_int} effective dimensions, and enlarging the issuer coalition has non-monotonic effects — institutional complexity is not institutional resilience. Every physical-provenance regime reaches a model-dependent expiration frontier near c_syn/V ≈ {expiration_frontier}.

For *Technology in Society* readers the paper offers a societal reading of the cost terms (who pays for credibility, who bears verification, what switching disrupts), an accessibility–security trade-off, an account of trust relocation rather than trust elimination, a governance reading of the coalition results, and a technology-assessment diagnostic: institutions whose credibility rests on costly physical imitation need retirement plans as much as upgrade plans.

The manuscript is original and not under consideration elsewhere. All code, data-acquisition ledgers and the reproduction pipeline are public at {repo}. During preparation I used Devin (Cognition AI) to assist with simulation-code development and drafting; I reviewed the output and take full responsibility for the content.

Sincerely,

{author}
{affil}
"""

HIGHLIGHTS = """- Technological change can alter which authentication institution is viable
- Adaptive switching extends viability by {{viability_ext_T1_pct}}% under symmetric progress
- Lineage-preserving authentication is optimal only in a narrow technology window
- Inheriting predecessor bulk material adds no security against synthesis
- More markers or issuers need not make authentication more robust
"""

TITLE_PAGE = """{title}

Author: {author}

Affiliation: {affil}

Corresponding author: {author}, {affil}. E-mail and postal address as registered in Editorial Manager.

Acknowledgements: None.

Funding: This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

Declaration of competing interest: The author declares no competing interests.

CRediT author statement: {author}: Conceptualization, Methodology, Software, Formal analysis, Data curation, Visualization, Writing – original draft, Writing – review & editing.

Data and code availability: Code, data-acquisition ledger (dataset DOIs, retrieval timestamps, SHA-256 checksums) and the reproduction pipeline are deposited at {repo}. The empirical calibration uses public UCLA iron-meteorite datasets from the Astromaterials Data Repository (Astromat/IEDA).

Declaration of generative AI and AI-assisted technologies in the manuscript preparation process: During the preparation of this work the author used Devin (Cognition AI) in order to assist with simulation-code development and manuscript drafting. After using this tool, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.
"""


def main():
    c = canon()
    fill = dict(c, title=title(), repo=REPO, author=AUTHOR, affil=AFFIL)
    OUTDIR.mkdir(exist_ok=True)
    cover = COVER_MD.format(**fill)
    (OUTDIR / "TIS_COVER_LETTER_FINAL.md").write_text(cover)
    build_docx(cover).save(OUTDIR / "TIS_COVER_LETTER_FINAL.docx")
    hl = inject(HIGHLIGHTS, c)
    for line in hl.splitlines():
        assert len(line[2:]) <= 85, line
    (OUTDIR / "TIS_HIGHLIGHTS.txt").write_text(hl)
    build_docx(hl.replace("\n", "\n\n")).save(OUTDIR / "TIS_HIGHLIGHTS.docx")
    tp = build_docx(TITLE_PAGE.format(**fill))
    first = tp.paragraphs[0]
    first.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in first.runs:
        r.font.bold = True
    tp.save(OUTDIR / "TIS_TITLE_PAGE.docx")
    print("wrote TiS cover letter, highlights, title page")


if __name__ == "__main__":
    main()
