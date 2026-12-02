# TiS citation-neighborhood audit

Search: Crossref API, ISSN 0160-791X, 21 topic queries (technology assessment, institutional adaptation, trust in technology, authentication, counterfeiting, provenance, obsolescence, socio-technical transition, security technology, verification, digital currency, blockchain trust, resilience, CBDC, cryptocurrency institutions, forgery, identity verification, lock-in, emerging-technology governance, space-resource governance). Raw responses and ledger: `data/raw/tis_crossref_search/`. Candidate abstracts/highlights were read on ScienceDirect (`data/raw/tis_reference_checks/sciencedirect_abstracts.json`); metadata in `data/raw/tis_reference_checks/*.json`.

Inclusion rule: a TiS paper is cited only where it supports a specific proposition in the text. Queries for "authentication", "counterfeiting", "forgery" and "provenance" returned no directly matching TiS articles beyond those below.

## Cited TiS papers

| Paper | Actual relevance | Manuscript section | Specific proposition supported |
|---|---|---|---|
| De Filippi, Mannan & Reijers (2020), 10.1016/j.techsoc.2020.101284 | Argues blockchain is a "confidence machine", not trustless; confidence depends on governance of a distributed set of actors | §1, §2.1, §7.5 | Authentication technologies relocate trust rather than eliminate it |
| Garrard & Fielke (2020), 10.1016/j.techsoc.2020.101298 | Blockchain provenance in aquaculture; trustworthiness limited at the physical-to-record interface; little value beyond digitalization | §1, §2.1 | Digital provenance layers inherit the limits of the physical authentication point |
| Pu & Lam (2023), 10.1016/j.techsoc.2022.102176 | Blockchain certificates: benefits mainly in verification cost and decision making | §1, §2.1 | Authentication technology changes verification costs borne by checking parties (\(C_V\)) |
| Laatikainen, Mustak & Hickman (2025), 10.1016/j.techsoc.2025.102859 | SSI adoption antecedents include technology and governance factors; societal outcomes | §1, §2.1 | Viability of authentication infrastructure depends on governance, not cryptographic strength alone |
| Sule, Zennaro & Thomas (2021), 10.1016/j.techsoc.2021.101734 | Digital-identity ecosystem; cyber resilience; stakeholders | §1, §2.1 | Identity/authentication as societal infrastructure |
| Nelson & Gorichanaz (2019), 10.1016/j.techsoc.2019.04.007 | Trust as instrumental value in emerging-technology governance | §2.1 | Trust is a governance value of technological institutions |
| Perdana, Arifin & Quadrianto (2025), 10.1016/j.techsoc.2025.102838 | Algorithmic governance in central banking: accountability, resilience | §2.1 | Monetary technological infrastructure raises governance questions beyond technical design |
| Hadjilambrinos (1998), 10.1016/S0160-791X(98)00004-9 | Technological regimes as framework for evaluating technological systems in social context | §1, §2.1 | Authentication architectures as technological regimes embedding social choice |
| Martin (1996), 10.1016/S0160-791X(96)00029-2 | Vulnerability of large technological systems shaped by interest groups | §2.1, §7.5 | Vulnerability depends on system organization; complexity ≠ resilience |
| Carlsen et al. (2010), 10.1016/j.techsoc.2010.07.002 | Decision guidance for socially disruptive, co-evolving technologies; external scenarios | §1, §2.1, §7.5 | Scenario-based, non-calendar technology assessment |
| Guston & Sarewitz (2002), 10.1016/S0160-791X(01)00047-1 | Real-time technology assessment, early warning, technology choice | §1, §2.1, §7.5 | Model as forward-looking TA diagnostic |
| Mellal (2020), 10.1016/j.techsoc.2020.101347 | Review of obsolescence typologies and replacement strategies | §1, §2.1 | Institutional exit as an obsolescence/replacement decision |
| Bennich (2024), 10.1016/j.techsoc.2023.102436 | Institutional (normative, mimetic) pressures to digitalise without market competition | §2.1 | Issuers without competitive pressure still face institutional pressure to change technology |

13 of 37 references are TiS papers, all used for a stated proposition.

## Considered and not cited

| Paper | Reason |
|---|---|
| Fox & Griffy-Brown (2023), TiS Briefing on technology assessment | No abstract accessible to verify content; Guston & Sarewitz (2002) and Carlsen et al. (2010) cover the proposition |
| Umar (2025), cyber-attacks and cryptocurrency markets | Market-return study; no institutional-authentication proposition |
| Bakhtiar et al. (2023), cryptocurrency network effects | Asset-pricing focus; would steer framing toward crypto markets |
| Engle et al. (2026), cryptocurrency literacy and victimization | Consumer-fraud behaviour; outside model scope |
| Wang et al. (2021), identity in digital surveillance | Surveillance ethics; not about authentication cost asymmetries |
| Farooq et al. (2024), trust in online voting | Voting adoption; tangential |
| de la Mothe (2004), institutional governance of technology | Broad essay; no specific proposition beyond those already supported |
| Delvenne et al. (2011), parliamentary TA institutions | TA institutions per se, not TA method for institutions |

## Non-TiS references retained / removed

Retained: monetary-search counterfeiting models, isotope/meteorite provenance, PUF and physical-ledger novelty boundary, transition and lock-in theory (all support the frozen model). Removed as TFSC-neighborhood-only: Kopyto et al. (2020, TFSC) and Wang et al. (2023, TFSC). Li et al. (2015, TFSC) retained because it supports formal transition modelling.
