# TiS hostile pre-submission review

Severity: FATAL / MAJOR / MODERATE / MINOR. Status after revision in brackets.

## Reviewer A — Technology and society

1. MAJOR — Is the paper about society or about a currency? The model sections (§3–5) remain currency-specific. [Resolved: title, abstract and §1 lead with authentication as institutional infrastructure; PCPC is introduced as an extreme test case in paragraph 4; new §7.5 gives the societal reading of C_I, C_V, C_F, C_switch, trust relocation, governance and TA implications.]
2. MODERATE — Societal claims are interpretive, not empirical. [Acknowledged: §7.5 ends by stating the framework does not predict adoption or legitimacy; §7.7 lists uptake, legitimacy, unequal access as unmodelled.]
3. MINOR — Space/federation language could read as speculative. [Resolved: §1 states no result depends on extraterrestrial assumptions; §7.6 retained as test-environment explanation.]

## Reviewer B — Authentication/security

1. MAJOR — Single-parameter adversaries and MVN measurement may overstate verification power. [Retained as limitation (§7.7); sensitivity analyses in §6 change no sign. No new analysis needed.]
2. MODERATE — Lineage-preserving inclusion architecture is unproven at scale. [Stated in §7.7; R3 window is reported as narrow and model-dependent.]
3. MINOR — Comparison with blockchain could be read as advocacy. [Table 6 limited to chronological linkage/tamper evidence; §2.1 cites De Filippi et al. (2020) against trustlessness.]

## Reviewer C — Institutional/economic modelling

1. MAJOR — Are transitions tautological given hard viability thresholds? [Addressed in text: transitions are viability-forced by construction of the constraint set, which is why switching costs produce no hysteresis; this is reported as a finding about when lock-in theory applies (§7.2, §7.5), not as evidence of lock-in. Rule B/C variants and threshold sensitivity in §6.]
2. MODERATE — Normalized costs prevent calibration to real institutions. [Limitation; results stated as ratios/orderings.]
3. MINOR — Forward-looking rule C equals rule A. [Reported transparently in §5.8.]

## Cross-cutting

- Novelty: material-domain chaining S_t = f(S_{t−1}, X_t) with endogenous institutional exit; boundary in §2.5. Adequate.
- Statistics/reproducibility: fixed seeds, canonical registry, public code, tests. Adequate.
- Figures/tables: all 10 figures and 6 tables cited and inserted after first citation.
- Claim strength: no adoption, desirability or universality claims.

Unresolved FATAL: none. Unresolved feasible MAJOR: none.
