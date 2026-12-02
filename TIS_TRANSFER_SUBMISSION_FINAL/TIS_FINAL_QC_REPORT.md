# TiS final QC report

| Check | Result |
|---|---|
| Canonical values | All numbers in manuscript, cover letter, highlights injected from `results/canonical_results.json`; hardcode scan of changed blocks clean |
| Frozen results | Unchanged (see `TIS_SEMANTIC_CONSISTENCY_AUDIT.md`); sections 3–6, figures, tables untouched |
| Tests | `make test`: 22 passed (13 baseline + 9 TiS); tests build into a temp dir and do not alter packaged files |
| Raw LaTeX in document.xml | 0 |
| Markdown artifacts (`**`, backticks, pipes) | 0 |
| OMML | >100 `m:oMath` |
| docGrid / linePitch | absent |
| Figures 1–10, Tables 1–6 | all cited; inserted after first citation; separate `figures/Figure_N.png`; editable tables DOCX + PPTX |
| Citations ↔ references | 38/38 bidirectional (APA, alphabetical) |
| Reference existence | Crossref bibliographic check, `data/raw/tis_reference_checks/ledger_crossref_biblio.csv`; non-Crossref items (books, arXiv, chapter, David 1985) carried over from the TFSC reference-existence audit |
| Abstract | 234 words (≤250) |
| Keywords | 7 (1–7) |
| Highlights | 5 bullets, max 79 characters (≤85) |
| Anonymization | Main manuscript has no author, affiliation, repo URL or "TFSC"; reproducibility bundle has author, affiliation and repo URL replaced by placeholders (tested); identifying items only on title page and cover letter |
| GenAI declaration | Separate section before References, Elsevier wording |
| Rendering (LibreOffice PDF) | Manuscript 25 pp; cover letter 2 pp; title page 1 p; visual check passed |
| TFSC string | Absent from manuscript; only in cover letter transfer paragraph and this package's audit documents |
| Raw data persistence | Journal pages, Crossref searches and reference checks stored under `data/raw/` with SHA-256 ledgers |
| APC | Subscription route, no fee |
| JCR quartile | UNVERIFIED (Clarivate login) |

HOLD (human-only): author biography (≤100 words), corresponding-author e-mail/ORCID in Editorial Manager.
