# Technology in Society (TiS) — current journal requirements audit

Access date: 2026-12-02 (UTC 07:21). Official pages were captured with the session browser (curl returns HTTP 403) and stored, with SHA-256, in `data/raw/journal_guidelines_tis/` (`ledger.csv`).

| Source | URL |
|---|---|
| Guide for Authors | https://www.sciencedirect.com/journal/technology-in-society/publish/guide-for-authors |
| Aims & Scope | https://www.sciencedirect.com/journal/technology-in-society/about/aims-and-scope |
| Insights (metrics) | https://www.sciencedirect.com/journal/technology-in-society/about/insights |
| Open access options | https://www.sciencedirect.com/journal/technology-in-society/publish/open-access-options |
| Journal home | https://www.sciencedirect.com/journal/technology-in-society |

## Requirements and compliance

| Item | Official requirement (verified) | This package |
|---|---|---|
| Aims & Scope | Intersection of technological change with social, economic, business and digital transformation; effects on socio-cultural structures, economic systems, governance frameworks, organizational practices; quantitative, mixed-methods and theoretical work welcome; includes technology forecasting, government policy, ethics, technology assessment | Framed as technology → institutional authentication → social/economic/governance consequences; technology-assessment implications in §7.5 |
| Article types | Guide does not list article types or word limits for research papers | UNVERIFIED (no limit stated); manuscript submitted as a full research article |
| Review model | Double anonymized | Separate `TIS_TITLE_PAGE.docx`; `TIS_MAIN_MANUSCRIPT_FINAL.docx` contains no author name, affiliation, acknowledgements or repository URL |
| Abstract | Concise, factual, ≤250 words, stand-alone, avoid references | 234 words (token-injected), no citations |
| Keywords | 1–7, English, avoid general/plural terms and multiple concepts ("and", "of") | 7 keywords |
| Highlights | Recommended; separate editable file, "highlights" in file name; 3–5 bullets, ≤85 characters each incl. spaces | `TIS_HIGHLIGHTS.txt` / `.docx`, 5 bullets, max 79 characters (asserted in build) |
| Graphical abstract | Optional (encouraged) | Not supplied (optional) |
| Figures | Separate files, logical naming, caption for each | `figures/Figure_1.png`–`Figure_10.png` + `FIGURE_CAPTIONS.txt`; also inline in manuscript after first citation |
| Tables | Editable text, cited in text, may be placed next to relevant text | Inline editable Word tables + `TIS_TABLES_EDITABLE.docx` + editable PPTX |
| References | Any consistent style at submission; in-text APA style; list alphabetical then chronological; a/b/c for same author-year | APA 7 author–date, alphabetical, 37 entries, bidirectionally checked |
| Declarations | Funding, competing interests, CRediT statement | Funding + competing interests in manuscript (non-identifying); CRediT on title page |
| Generative AI | Separate section before references titled "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process" | Present with Elsevier template wording |
| Author biography | Biography ≤100 words per author, editable | HOLD — author to supply (not fabricated) |
| Research data | Option C: deposit data in a relevant repository and cite/link at submission | Public code+ledger repository linked on title page and cover letter; raw datasets cited by DOI |
| Publication model | Hybrid: subscription ("No publication fee charged to authors") or open access, APC USD 4,210 excl. taxes | Subscription route; no OA option selected; no mandatory APC |
| Journal Impact Factor | 12.9 (ScienceDirect Insights / journal home) | Verified on Elsevier pages only |
| CiteScore | 25.4 | Verified on Elsevier pages |
| JCR quartile | Not accessible (Clarivate JCR requires login) | UNVERIFIED |
| Article transfer | Transferred manuscripts are independently reviewed by the new journal's editors | Cover letter states transfer context without implying endorsement |

## Rule conflicts resolved

- Account rule "Vancouver numbered citations" conflicts with TiS (APA in-text). Journal requirements take precedence: APA author–date used.
- Account rule "figures inline + editable PPTX" and TiS "figures as separate files": both supplied.
