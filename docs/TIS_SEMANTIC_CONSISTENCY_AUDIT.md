# TiS semantic-consistency audit (changed pathways only)

Scope: text changed for TiS (title, abstract, keywords, §1, §2.1, §7.4 wording, §7.5 new, §7.7 additions, §8 last sentence, declarations, cover letter, highlights). Sections 3–6, figures, tables and all simulation outputs are unchanged from the TFSC-QC baseline; no simulation was rerun.

| Claim in TiS text | Canonical source / baseline statement | Estimand, direction, unit preserved | Status |
|---|---|---|---|
| Symmetric progress: fixed → rotating → exit | §5.7, `sim_trajectories.csv` | regime sequence | PASS |
| Adaptive switching extends viability by `viability_ext_T1_pct`% of horizon | `sim_adaptation.csv` (token) | % of 40-step horizon, not % security | PASS |
| Lineage-preserving optimal only for `T2_r3_steps`-step window (attacker-favoring) | §5.7, `sim_trajectories.csv` | steps on T2 | PASS |
| Defender-favoring: adaptation adds nothing | §5.8, Δ_adapt = 0 on T3 | Δ_adapt | PASS |
| Discontinuous breakthrough forces direct exit | §5.7 T4 fixed → exit | regime sequence | PASS |
| Bulk predecessor inheritance adds no security once synthesis reproduces final state | §5.3, F3 | security increment = 0 | PASS |
| Coalition-size effect non-monotonic, geometry-dependent | §5.2, Table 2 | CRT_0.5 vs N | PASS (no "larger is worse" claim) |
| `n_elements` markers collapse to ≈ `d_eff_int` effective dimensions | `empirical_separability.csv` | d_eff | PASS |
| No hysteresis or path dependence detected | §5.8, `sim_hysteresis.csv`, `sim_pathdep.csv` | null result | PASS |
| Expiration frontier near c_syn/V ≈ `expiration_frontier`, model-dependent | §5.4, Table 1, F6 | normalized cost ratio | PASS |
| Above c_ver/V ≈ `c_ver_exit` all physical-provenance regimes fail (Fig. 9) | §5.7 regime map, `sim_regime_map.csv` | normalized verification cost | PASS |
| Stronger verification raises C_V; accessibility–security trade-off | viability constraint C_V < c̄_V (§3.7) | interpretation, no new number | PASS (interpretive) |
| Trust relocated, not eliminated | interpretation; no trustless claim anywhere | — | PASS |
| Institutional complexity ≠ resilience | d_eff collapse | interpretation | PASS |
| Meteorite data calibrate physical distinguishability only | §4, §7.7 | — | PASS |

Checks: all analysis-derived numbers in manuscript, cover letter and highlights come from `{{token}}` injection (hardcode scan of changed blocks: no numeric literals other than section numbers and citation years). No claim of real-world adoption, universal feasibility, blockchain superiority or trustlessness. The word "management" no longer appears as an implication label (§7.4 now "institutional-design implication").
