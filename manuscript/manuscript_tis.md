# When Authentication Technologies Expire: Institutional Adaptation, Switching, and Exit under Technological Change

## Abstract

Many social institutions — currencies, certificates of origin, credentials, tamper-evident seals — depend on costly physical authentication: authorized parties must update an authenticated state more cheaply than adversaries can reconstruct it, and users must verify it affordably. Technological change erodes these cost asymmetries at different rates. We model authentication as institutional infrastructure whose viability is technology-dependent. Authentication architectures — fixed provenance, rotating provenance, lineage-preserving physical chaining and exit — compete along technology trajectories that change assay, synthesis, microfabrication and verification costs, and an issuer chooses among them under switching costs. A physical-provenance currency serves as an extreme test case, calibrated on {{n_samples}} measured iron-meteorite fingerprints and analysed by Monte-Carlo simulation and closed-form bounds. Under symmetric progress the optimal sequence is fixed \(\rightarrow\) rotating \(\rightarrow\) exit, and adaptive switching extends viability by {{viability_ext_T1_pct}}% of the horizon. Under attacker-favoring progress, lineage-preserving authentication is optimal for only a {{T2_r3_steps}}-step window; under defender-favoring progress adaptation adds nothing; a discontinuous breakthrough forces direct exit. Inheriting predecessor bulk material adds no security once synthesis can reproduce the final state, adding contributors has non-monotonic, geometry-dependent effects, and {{n_elements}} markers collapse to about {{d_eff_int}} effective dimensions, so added technical layers need not add robustness. No hysteresis or path dependence is detected. Every physical-provenance regime reaches a model-dependent expiration frontier near \(c_{\mathrm{syn}}/V \approx {{expiration_frontier}}\). Technological change can alter which authentication institution is socially and economically viable, not only how secure an incumbent remains.

**Keywords:** technological change; institutional adaptation; authentication; technology assessment; counterfeiting; obsolescence; trust

## 1. Introduction

Societies rely on authentication infrastructures to decide what counts as genuine: coins and banknotes, certificates of origin, educational and professional credentials, identity documents, tamper-evident seals and forensic product markers. These infrastructures are institutions as much as technologies. Their credibility rests on a cost asymmetry set by the prevailing state of technology: an authorized party must be able to produce or update an authenticated state cheaply, an adversary's reconstruction of that state must be expensive, and ordinary users must be able to verify it affordably. When assay, synthesis, fabrication or verification technologies change, each side of this asymmetry moves at its own rate. Technological change therefore affects such institutions not only by lowering their security but by changing who can reproduce an authenticated state, what verification costs its users, how much coordination among issuers credibility requires, whether the institution must be redesigned, and when its continued use ceases to be rational.

This paper addresses a general question: *how does technological change alter the viability of institutions that depend on costly physical authentication, and what happens when societies must adapt, switch architectures, or abandon such institutions?* The question lies where research on technological regimes and technology choice (Hadjilambrinos, 1998), on the assessment of socially disruptive technological change (Carlsen et al., 2010; Guston & Sarewitz, 2002) and on technological obsolescence (Mellal, 2020) meets the economics of counterfeiting and the study of socio-technical transitions (Geels, 2002; Markard et al., 2012). Studies of digital authentication — blockchain provenance (Garrard & Fielke, 2020), blockchain certificates (Pu & Lam, 2023) and digital identity (Laatikainen et al., 2025; Sule et al., 2021) — show that authentication technologies redistribute trust and governance burdens rather than removing them (De Filippi et al., 2020). What is missing is a model in which the institutional object is the authentication *architecture* itself and its viability is governed by the economics of adversarial reproduction.

We supply such a model. Authentication architectures are institutional states, technology is a trajectory through a space of normalized costs, and the decision to keep, switch or abandon an architecture is made endogenously by an issuer facing switching costs. Four quantities organize the societal reading of the model: the authorized cost of maintaining institutional credibility (\(C_I\)), the verification burden carried by legitimate users and infrastructure (\(C_V\)), the barrier to unauthorized imitation (\(C_F\)), and the institutional disruption of changing architecture (\(C_{\mathrm{switch}}\)).

The theory needs a demanding test case in which scarcity of the substrate cannot rescue the institution. Commodity money provides one, because monetary systems have historically been constrained by authentication as much as by scarcity (Sargent & Velde, 2002), and monetary-search models already formalize the joint role of production cost and verification in counterfeiting (Fung & Shao, 2016; Nosal & Wallace, 2007; Shao, 2014). We therefore instantiate the framework as a Physical Chained Provenance Currency (PCPC): an issuer marks batches of an abundant substrate (iron) with a public, dated, isotopically fingerprinted source mixture and may physically inherit authenticated predecessor material. The currency is an extreme computational test case, not a policy proposal. No social adoption is demonstrated or claimed, all costs are normalized rather than asserted in monetary units, and the federated multi-source setting serves only to generate diverse, measurable source fingerprints; no result depends on extraterrestrial assumptions.

The main finding concerns the transition structure rather than the currency: technological progress changes which authentication institution is optimal, not merely how secure a fixed one remains. Fixed provenance yields to rotating provenance, lineage-preserving physical chaining is optimal only in a narrow corridor of microfabrication cost, and every physical-provenance regime reaches a technological expiration frontier beyond which exit is the rational institutional response. The value of adaptation is itself technology-dependent: it extends viability under symmetric progress, is zero under defender-favoring progress, and is dominated by early exit under attacker-favoring progress. For technology assessment, the implication is that institutions whose credibility rests on costly physical imitation need retirement plans as much as upgrade plans.

## 2. Related literature and conceptual boundary

### 2.1 Authentication, technology and institutions

Technological systems can be analysed as regimes that embed social choices (Hadjilambrinos, 1998), and the vulnerabilities of large technological systems are shaped by the interests of the groups that build and maintain them (Martin, 1996). Authentication infrastructures fit both descriptions: they are socio-technical regimes whose credibility depends on measurement devices, issuer coordination and user routines, and whose weaknesses are not purely technical. Work on digital authentication makes the institutional dimension explicit. Blockchain systems are better described as confidence machines that relocate trust to a distributed set of actors and to their governance structures than as trustless technologies (De Filippi et al., 2020). In a food value chain, recording provenance on a blockchain adds little beyond digitalization in general, because the trustworthiness of provenance data is limited where physical items enter the record (Garrard & Fielke, 2020). Blockchain certificates mainly change verification costs and decision processes for the parties who check credentials (Pu & Lam, 2023), and the adoption of digital and self-sovereign identity depends on governance, ecosystem and societal factors rather than on cryptographic strength alone (Laatikainen et al., 2025; Sule et al., 2021). Trust acts as an instrumental value in the governance of emerging technologies (Nelson & Gorichanaz, 2019), and algorithmic systems in central banking raise governance, accountability and resilience questions that technical design alone does not settle (Perdana et al., 2025).

Transition research supplies the dynamic vocabulary. The Multi-Level Perspective describes incumbent regimes displaced by niche alternatives under landscape pressure (Geels, 2002); transition studies have matured into formal, model-based analysis (Li et al., 2015; Markard et al., 2012); and the economics of technological lock-in supplies the switching-cost and path-dependence hypotheses we test (Arthur, 1989; David, 1985). Institutional pressures can also drive technological change in organizations that face little market competition (Bennich, 2024), which is the position of many authentication issuers. Technology assessment asks how societies can anticipate the consequences of technologies whose effects co-evolve with social arrangements (Carlsen et al., 2010; Guston & Sarewitz, 2002), and the obsolescence literature asks when and how ageing technological systems should be replaced (Mellal, 2020). This study contributes to these literatures by modelling the *material* authentication layer and by treating the authentication architecture itself as the institutional object that technological change can render obsolete.

### 2.2 Commodity money and counterfeiting

Sargent and Velde's history of small change shows commodity monetary systems are authentication-constrained, not merely scarcity-constrained (Sargent & Velde, 2002). Monetary-search theory models counterfeiting as a cost/verification equilibrium: in random-search models counterfeiting threatens the existence of monetary equilibrium (Nosal & Wallace, 2007); competitive-search extensions generate equilibria where counterfeit quality and seller verification co-determine outcomes (Fung & Shao, 2016; Shao, 2014). Debasement and seigniorage analysis (Redish, 2000) supplies the issuer-side cost framework. All of this literature treats the authentication target as fixed in time; PCPC adds the target state itself as a policy variable.

### 2.3 Material provenance

Isotopic and multi-element provenance is a mature forensic science: lead-isotope sourcing in archaeometallurgy (Gale & Stos-Gale, 2000), Bayesian isotope mixing models for source apportionment (Longman et al., 2018), and — most relevant here — iron-meteorite chemical and isotopic classification, where five decades of INAA/RNAA analysis distinguish parent-body reservoirs by Ni, Co, Cu, Ga, Ge, As, Sb, W, Re, Ir, Pt and Au abundances (Anand et al., 2024; Ni et al., 2020; Wasson et al., 2021). These datasets provide our empirical fingerprint space. Note that cosmogenic overprinting modifies Fe and Cr isotopes in iron meteorites, so group-level elemental abundances (not single-isotope ratios) form the robust calibration target (Anand et al., 2024).

### 2.4 Dynamic anti-counterfeit systems and PUFs

Physical unclonable functions exploit manufacturing disorder for per-object authentication (Pappu et al., 2002). Two hardware literatures approach our mechanism: dynamic PUFs, whose responses change with query timing (Meguerdichian & Potkonjak, 2011; Xiong et al., 2019), and reconfigurable PUFs, whose challenge–response map is issuer-updatable. PCPC differs in kind: the *batch* state is issuer-selected and rotates across a money supply; predecessor dependence is a property of the monetary stock, not of a single device. Tagants and forensic markers (lanthanide signatures, DNA markers) provide per-batch identity without state chaining (Kennedy et al., 2017).

### 2.5 Physical ledgers and the novelty boundary

Prior "physical blockchain" work chains *digital records about* physical objects: chemical signatures hashed to Ethereum (Kennedy et al., 2017), DNA-steganographic signature materials cross-referenced over time (Zhang, 2019), physical hashes of toolpaths for additive-manufacturing integrity (Brandman et al., 2020), and material fingerprints embedded in Digital Product Passport verifiable credentials (Abdallah et al., 2026). In all of them the chain is cryptographic and digital; the physical layer supplies a key or tag, not the state being chained. We found no prior mechanism satisfying \(S_t = f(S_{t-1}, X_t)\) *in the material domain* for monetary or authentication purposes. This is the novelty under test — tested, not assumed: the falsification criteria in §6 include the possibility that physical chaining adds nothing.

## 3. Theoretical framework

### 3.1 Federated source materials

Let \(N\) sources (polities, regions, ore bodies — in the test setting, planetary sources) supply the substrate. Source \(i\) carries fingerprint \(\mathbf{x}_i \in \mathbb{R}^{d}\) in log-concentration or isotope space; iron is the bulk substrate, not necessarily the authentication channel — the distinction matters because bulk-substrate abundance is the premise, while authentication rides on whichever marker dimensions are separable (§5.1).

### 3.2 Time-indexed state rotation

Batch \(t\) has public weights \(\mathbf{w}_t \in \Delta^{N-1}\) and state
\[
\mathbf{y}_t = g\!\left(\sum_i w_{it}\mathbf{x}_i\right) + \boldsymbol{\epsilon}_t,
\qquad \boldsymbol{\epsilon}_t \sim \mathcal{N}(0,\Sigma_{\mathrm{mfg}}),
\]
where \(g(\cdot)\) captures processing fractionation and \(\Sigma_t = \Sigma_{\mathrm{mfg}} + \Sigma_{\mathrm{analyt}}\). The pair \((D_t, \mathbf{y}_t)\) — date code and target fingerprint — is public; secrecy of \(\mathbf{w}_t\) is examined only as a sensitivity analysis. Figure 1 summarizes the architecture.

### 3.3 Physical predecessor linkage

PCPC adds authenticated predecessor material \(\mathbf{p}_{t-1}\) at fraction \(\alpha\):
\[
\mathbf{y}_t = g\!\left[\alpha\,\mathbf{p}_{t-1} + (1-\alpha)\sum_i w_{it}\mathbf{x}_i\right] + \boldsymbol{\epsilon}_t,
\qquad \alpha \in \{0, 10^{-4}, 10^{-3}, 10^{-2}, 0.05, 0.10\}.
\]
Two architectures implement this. *M3a, bulk inheritance*: predecessor metal is remelted and homogenized. *M3b, lineage-preserving inclusions*: predecessor material is embedded as micro-inclusions at volume fraction \(\alpha_{\mathrm{incl}}\), isotopically resolvable from the matrix — macroscopically usable currency with microscopically preserved lineage.

### 3.4 Verification

A candidate coin yields observation \(\mathbf{z}\); acceptance requires
\[
D_M^2 = (\mathbf{z}-\mathbf{y}_t)^{\top}\Sigma_t^{-1}(\mathbf{z}-\mathbf{y}_t) \le \tau,
\qquad \tau = \chi^2_{d_{\mathrm{eff}}}(1-\beta),
\]
with \(\beta\) the false-reject level (10\(^{-3}\) in our runs). Because markers are correlated, all results are reported against the *effective* dimension \(d_{\mathrm{eff}}\), defined as the eigenvalue participation ratio of the fingerprint covariance — mandatory given our empirical finding that {{n_elements}} raw elements collapse to \(d_{\mathrm{eff}} \approx {{d_eff_int}}\). For M3b, verification is multilevel: matrix composition, inclusion composition, and inclusion spatial statistics.

### 3.5 Counterfeiter optimization

Attack classes: **A0** generic substrate copy; **A1** assay-aware synthesis of the public target; **A2** partial source access \(q = k/N\) with best-approximation forgery; **A3** full isotope engineering at cost \(c_{\mathrm{syn}}\) per unit mass; **A4** microstructure-capable synthesis; **A5** asymptotic fabrication (\(c_{\mathrm{syn}} \to 0\)). The attacker minimizes
\[
C_F = \min\left(C_F^{\mathrm{source}},\, C_F^{\mathrm{syn}}\right),
\]
plus, under M3b, a lineage term \(C_F^{\mathrm{lineage}} \ge \alpha_{\mathrm{incl}}\kappa V\) per unit forged value: forged mass \(M\) requires \(\alpha_{\mathrm{incl}}M\) of *genuine* predecessor metal worth its circulation value, \(\kappa \ge 1\) a collection premium. This is the honest core of chaining: predecessor coins circulate, so the constraint is a supply constraint, not a secrecy assumption. Figure 2 illustrates the attacker geometry.

### 3.6 Economic viability

With pass probability \(P_F\) and realizable value \(V_t\),
\[
E[\Pi_F] = P_F V_t - C_F, \qquad \mathrm{MRA}_t = \frac{C_F(t)}{C_I^{\mathrm{rotate}}(t)},
\]
where \(C_I^{\mathrm{rotate}}\) is issuer rotation cost. A state is counterfeit-resistant when \(E[\Pi_F] < 0\). Series rotation adds an amortization effect: forging is profitable only if development cost recovers within the residual circulation lifetime \(V_t(a)\) of the series, with \(\rho_T = T_F/T_R\) the attacker-to-rotation time ratio.

### 3.7 Technology state and endogenous institutional adaptation

We place the static model inside an institutional-choice problem. Define a technology state \(\boldsymbol\theta_t = (c_{\mathrm{assay},t},\, c_{\mathrm{syn},t},\, c_{\mathrm{micro},t},\, c_{\mathrm{ver},t},\, q_t)\), all normalized to unit face value \(V\): respectively the costs of identifying a target state, of synthetic compositional reconstruction, of reproducing microstructural (lineage-preserving) features, of authorized verification, and attacker access to legitimate source material. Technological progress is *movement through this parameter space* — we make no calendar-time claims.

The issuer selects an authentication regime \(r_t \in \mathcal{R} = \{R_0, R_1, R_2, R_3, R_4\}\): \(R_0\) unengineered commodity money; \(R_1\) fixed provenance; \(R_2\) rotating provenance; \(R_3\) lineage-preserving physical chaining (M3b); \(R_4\) exit from physical-provenance authentication. (Bulk chaining M3a is a tested-and-dominated architecture, not a candidate regime — §5.3.) A regime is viable at \(t\) iff three constraints hold: expected counterfeit profit \(E[\Pi_F] < 0\) under the operative attacker, verification burden \(C_V < \bar{c}_V\), and issuer cost \(C_I < \bar{c}_I\); thresholds are sensitivity-tested below. The issuer's objective is
\[
r_t^* = \arg\min_{r \in \mathcal{R}}\;\big[C_I(r,\boldsymbol\theta_t) + C_V(r,\boldsymbol\theta_t) + E[L_F(r,\boldsymbol\theta_t)] + \kappa\, C_{\mathrm{switch}}(r_{t-1}, r)\big],
\]
which yields the general switching rule: move from \(r_a\) to \(r_b\) when \(L(r_b, \boldsymbol\theta_t) + C_{\mathrm{switch}}(r_a, r_b) < L(r_a, \boldsymbol\theta_t)\). We run three issuer specifications — Rule A (myopic, \(\kappa{=}0\)), Rule B (switching-cost-aware, \(\kappa \in \{0.1, 0.25, 0.5, 1\}\)), and Rule C (forward-looking discounted loss, \(\beta = 0.9\), solved by backward induction) — over four technology trajectories: **T1** symmetric progress (all costs decay together), **T2** attacker-favoring (synthetic reconstruction cheapens fastest, \(q_t\) rises), **T3** defender-favoring (verification and issuer-side costs fall fastest), and **T4** a discontinuous synthetic-fabrication breakthrough. Technological obsolescence is the region \(\mathcal{O}\) where no physical-provenance regime is viable. Adaptation value is \(\Delta_{\mathrm{adapt}} = L_{\mathrm{fixed}} - L_{\mathrm{adaptive}}\), the cumulative-loss difference between the best fixed architecture and the adaptive sequence; we also report viability extension (fraction of the technology horizon in which any provenance regime survives) and, separately, immediate-exit loss as a baseline.

## 4. Empirical calibration and simulation design

**Analysis A (demonstration).** Twenty-three AstroMat/IEDA datasets (UCLA iron-meteorite archive) yield {{n_samples}} sample-level, {{n_elements}}-element records; {{n_groups}} chemical groups have complete fingerprints. Group centroids serve as source distributions — a defensible demonstration calibration, *not* a claim about planetary compositions. Within-group log-sd supplies analytical noise; the group covariance gives \(d_{\mathrm{eff}} = {{d_eff}}\).

**Analysis B (generalized sweep).** Source separation \(\Delta/\sigma \in \{0.1,\dots,8\}\), \(d_{\mathrm{eff}} \in \{2,\dots,32\}\), \(N \in \{3,\dots,50\}\), \(q \in [0,1]\), the \(\alpha\) grid above, \(c_{\mathrm{syn}}/V \in [10^{-3},10^{2}]\); \(R = 10^4\) replications where stochastic, with closed-form (noncentral-\(\chi^2\)) \(P_F\) verified against brute force. All costs are normalized by coin value \(V\) — we report cost *ratios* and phase boundaries, and do not assert dollar costs. Seed 20261003; full ledger in `data/acquisition_ledger.csv`.

## 5. Results

### 5.1 Fixed versus rotating provenance

An assay-aware attacker (A1/A3) defeats any *fixed* target at cost \(c_{\mathrm{syn}}\); rotation (M2) forces redevelopment per series, multiplying effective cost by the amortization factor (Fig. 3, Table 1). Rotation helps only through economics — it compresses the window in which development cost can be recovered — so MRA depends jointly on \(c_{\mathrm{syn}}/V\), \(T_F/T_R\) and residual series value, and collapses toward 1 as \(c_{\mathrm{syn}} \to 0\) (F5/F6 frontier).

### 5.2 Coalition dependence

Partial-source access (A2) is geometric, not cryptographic: the forger projects the target onto its attainable source subset. \(P_F(q)\) rises with \(q\) and falls with \(d_{\mathrm{eff}}\) (Fig. 4, Table 2). Two non-obvious findings: (i) for \(\Delta/\sigma \le 2\), even a *zero-source* mean attack passes verification at least half the time — \(\mathrm{CRT}_{0.5} = 0\) — because mixtures concentrate near the fingerprint centroid; (ii) consequently \(\mathrm{CRT}_{0.5}\) *falls* with \(N\) ({{crt05_sep8_n3}} at \(N{=}3\), \(\Delta/\sigma{=}8\), to {{crt05_sep8_n50}} at \(N{=}50\)): under this source geometry, coalition breadth alone degrades verification security — the coalition criterion holds with a sign twist. The effect is non-monotonic in general: whether enlargement helps or hurts depends on how added contributors shift separability in fingerprint space.

### 5.3 Incremental effect of physical chaining

Bulk inheritance adds nothing: under A3 the bulk target is a public deterministic function and needs no genuine predecessor — F3 is confirmed, M3a ≡ M2 (Fig. 3). Inclusion chaining adds the mass floor \(\alpha\kappa V\), which is the *only* term binding on non-synthetic attackers as well. The net benefit is positive only in a low-verification-burden corner (\(\alpha \ge {{lineage_alpha_min}}\) with cheap inclusion assay) and turns negative as assay burden grows (Fig. 5): chaining pays only where verifying it is cheap.

### 5.4 Synthetic-fabrication frontier

The phase diagram (Fig. 6) partitions \((\Delta/\sigma,\, c_{\mathrm{syn}}/V)\) into four quantitatively defined regions: *verification-limited* (\(\Delta/\sigma \lesssim 2\), mean attack succeeds), *viable* (P_F bounded and \(E[\Pi_F] < 0\)), *economically forgeable*, and *technologically obsolete* (\(c_{\mathrm{syn}}/V \lesssim 0.05\)). The security the system affords is therefore a statement about a cost frontier, not about impossibility — the expiration frontier (Proposition E) is a result, not a caveat.

### 5.5 Retrospective authentication depth

For M3b, inclusions make later money evidentiary about earlier money: the Bayes factor for a forged link at depth \(k\) is \(\approx 10^{{{retro_coarse_k1_log10_min}}}\)–\(10^{{{retro_coarse_k1_log10_max}}}\) at \(k{=}1\) across the inclusion-fraction grid against a coarse (3σ) inclusion-forger and stays \(\ge 10^{{{retro_coarse_k20_log10_int}}}\) at \(k{=}20\) (α = 0.10, Fig. 7). Against a near-perfect fabricator (0.5σ inclusion mismatch) evidence collapses to \(\mathrm{BF} \approx 10^{{{retro_fine_k1_log10_int}}}\) at \(k{=}1\) and \(\approx 10^{{{retro_fine_k20_log10_int}}}\) by \(k{=}20\) — retrospective authentication is real but capability-bounded (F7 conditionally survives).

### 5.6 Empirical demonstration

Real group fingerprints are strongly separated (median pairwise separation {{median_sep}} σ/dimension; range {{sep_min}}–{{sep_max}}) yet the {{n_elements}}-element space carries only \(d_{\mathrm{eff}} \approx {{d_eff_int}}\) effective dimensions — F2 confirmed on real data. Mixture distinguishability under partial-source access therefore behaves as the generalized model predicts near \(d_{\mathrm{eff}}{=}{{d_eff_int}}\) (Table 3): verification binds only above \(\Delta/\sigma \approx {{verif_sep_bound}}\). Solar-System-scale source diversity is sufficient *in principle*; whether it exists between arbitrary polities is an empirical question we do not answer.

### 5.7 Endogenous institutional transitions

Allowing the issuer to choose among regimes produces genuine technology-driven transitions (Fig. 8, Table 4). Under symmetric technological progress (T1) the endogenous sequence is fixed \(\rightarrow\) rotating \(\rightarrow\) exit: cheap synthesis first makes the fixed target forgeable (transition step {{T1_first_transition}}), then cheap reconstruction of successive targets defeats rotation, and exit follows. Under attacker-favoring progress (T2) the sequence is fixed \(\rightarrow\) rotating \(\rightarrow\) lineage-preserving \(\rightarrow\) exit — R3 is endogenously optimal for exactly {{T2_r3_steps}} of {{horizon_steps}} technology steps (steps {{T2_r3_first}}–{{T2_r3_last}}), the narrow corridor where bulk synthesis is already cheap enough to kill rotation but microfabrication remains costly enough that the lineage floor binds. Under defender-favoring progress (T3) fixed provenance never loses viability — no transition occurs. A discontinuous breakthrough (T4) takes the system directly from fixed provenance to exit in a single step: rotation cannot respond to a cost discontinuity because no intermediate regime occupies the post-breakthrough state. The regime map (Fig. 9) shows these transitions as frontiers in \((c_{\mathrm{syn}}/V, c_{\mathrm{ver}}/V)\) space: rotating provenance owns a vertical band at \(c_{\mathrm{syn}}/V \in [{{r2_band_lo}}, {{r2_band_hi}}]\) under affordable verification, fixed provenance dominates above it, and everything above \(c_{\mathrm{ver}}/V \approx {{c_ver_exit}}\) or left of the expiration surface falls to exit. The lineage regime's window is real but thinner than map resolution — visible only in trajectory space.

### 5.8 Adaptation value, hysteresis, and path dependence

Adaptation value is trajectory-dependent (Fig. 10). Under T1, adaptive switching beats the best fixed architecture by \(\Delta_{\mathrm{adapt}} = {{delta_adapt_T1}}\,V\) per {{horizon_steps}}-step horizon and extends provenance viability by {{viability_ext_T1_pct}}% of the horizon; the gain decays with switching weight \(\kappa\). Under T3 \(\Delta_{\mathrm{adapt}} = 0\) — there is nothing to adapt to. Under T2 and T4, adaptation is dominated by *immediate exit* (\(L_{\mathrm{adaptive}} - L_{\mathrm{exit}} = +{{delta_vs_exit_T2_abs}}\) and \({{delta_vs_exit_T4_abs}}\)): when adversarial technology wins the race, prolonged defense costs more than abandonment. Switching costs produce **no hysteresis**: transition steps are identical for \(\kappa \in \{0,\dots,1\}\) because every observed transition is *viability-forced* — incumbents fail a hard viability constraint rather than losing on cost margin, so switching cost has nothing to delay. Two technology paths converging to the same state yield identical endpoint regimes: no path dependence. Rule C (forward-looking, \(\beta{=}0.9\)) reproduces Rule A exactly — foresight adds nothing once viability boundaries dominate choice.

The three earlier nontrivial findings re-read dynamically: the bulk-chaining null persists (no regime index carries it); the coalition-size reversal shifts the attacker-cost surface and hence transition timing, not regime ordering; and the \(d_{\mathrm{eff}}\) collapse *accelerates* transitions — stronger fingerprint geometry lengthens the lineage window ({{r3_window_pen05_steps}} steps at penalty 0.5 vs {{r3_window_pen2_steps}} step at penalty 2 on T2).

## 6. Robustness and falsification tests

Table 5 reports the status of each pre-registered falsification criterion.

**Table 5.** Status of pre-registered falsification criteria.

| Criterion | Result |
|---|---|
| F1 source variability ≲ noise | \(\mathrm{CRT}_{0.5}=0\) for \(\Delta/\sigma \le 2\): **active** in the low-separability domain |
| F2 marker correlation | **confirmed empirically**: \(d_{\mathrm{eff}}={{d_eff}}\) for {{n_elements}} elements |
| F3 bulk chaining null | **confirmed**: M3a adds no cost under A3 |
| F4 inclusion verification too costly | **binds** for burden coefficients ≥ 2 |
| F5 MRA ≈ 1 | **approached** as \(c_{\mathrm{syn}}/V \to\) small |
| F6 synthetic cost < revenue | **collapse frontier** at \(c_{\mathrm{syn}}/V \approx {{expiration_frontier}}\) |
| F7 no retrospective evidence | survives only against coarse fabricators |

Sensitivity analyses (confidential weights, Fe-only vs multi-element, instrument heterogeneity, drift, adversarial mint optimization, old-series circulation) vary boundaries quantitatively but change no sign of the results above; the complete sensitivity tables are in `data/processed/`.

## 7. Discussion

### 7.1 The general mechanism

The results support a general claim: institutions whose credibility rests on the relative costs of authorized update, adversarial reconstruction, and verification possess a *technology-dependent viability frontier*, and crossing it changes the *identity* of the optimal institution, not merely its degree of security (Propositions A, B). The constructs that organize this are Material Rotation Asymmetry (\(\mathrm{MRA} = C_{\mathrm{reconstruct}}/C_{\mathrm{rotate}}\)), the technological expiration frontier, and adaptive viability extension — the extra technology range over which an adaptive institution survives relative to any fixed regime. All three generalize: any provenance-certification, anti-counterfeiting, or tamper-evidence institution faces the same structure.

### 7.2 Endogenous transitions and institutional adaptation

The endogenous sequences are the paper's core dynamic result. Technology trajectories produce distinct institutional histories: symmetric progress yields fixed \(\rightarrow\) rotating \(\rightarrow\) exit; attacker-favoring progress routes briefly through lineage-preserving chaining; defender-favoring progress freezes the incumbent; breakthrough progress jumps to exit. This maps onto transition theory's structure — landscape pressure (falling adversarial fabrication cost), incumbent regime (the current authentication architecture), niche architectures (alternative provenance regimes) — but as a *computable* transition: the frontiers are cost-ratio surfaces, not narrative stages (Geels, 2002; Li et al., 2015; Markard et al., 2012). Two nulls are as informative as the transitions: no hysteresis (transitions are viability-forced, so the lock-in logic of Arthur (1989) and David (1985) does not bind here), and no path dependence — the model's history-independence is itself a finding about when institutional switching-cost theory applies.

### 7.3 Why physical chaining fails under homogenization

Bulk predecessor remelting adds zero security once synthetic compositional matching is allowed (§5.3): *physical inheritance is not automatically institutional memory*. A physical ledger requires persistent predecessor information — information that survives in a form not cheaply reconstructible from the final bulk state. That is why only lineage-preserving microstructure carries chaining value, and why that value is confined to a corridor: it is a delaying architecture whose window is bounded above by adversarial microfabrication cost (Proposition D).

### 7.4 When adaptation extends viability — and when it does not

Adaptive switching outperforms fixed architectures under symmetric technological progress; under defender-favoring progress the incumbent fixed regime remains viable throughout, so adaptation provides no incremental benefit; and under attacker-favoring progress it loses to immediate exit (§5.8). The institutional-design implication is uncomfortable but explicit: for authentication institutions facing fast-advancing adversarial fabrication, *the rational institutional response is planned obsolescence*, not succession of upgrades (Propositions C, E). Enriched-isotope supply chains and separation cost structures (Scheibner, 2004) suggest these cost ratios move over multi-decade horizons; the fingerprint space is a depreciating asset and dimensionality, not only mixtures, must rotate.

### 7.5 Authentication as social infrastructure

Read societally, the cost terms of the issuer objective (§3.7) describe who bears the burden of an authentication institution. \(C_I\) is the authorized cost a society pays to keep the institution credible: rotating sources, re-certifying material and maintaining reference fingerprints. \(C_V\) is the verification burden carried by legitimate users and by the measurement infrastructure that serves them. \(C_F\) is the barrier faced by unauthorized imitation. \(C_{\mathrm{switch}}\) is the institutional disruption of changing architecture: withdrawing old series, retraining verifiers and replacing reference equipment. The viability conditions make a distributional point explicit: stronger verification is not automatically a better institution. A stricter verification standard lowers the counterfeit pass probability but raises \(C_V\), and once \(C_V\) exceeds what ordinary users and verifiers can afford, the institution excludes the users it is meant to serve. In the model, unaffordable verification is itself a route to exit: above \(c_{\mathrm{ver}}/V \approx {{c_ver_exit}}\) every physical-provenance regime fails (Fig. 9). Accessibility and security are therefore traded off within one institution rather than maximized separately.

Physical authentication does not eliminate trust; it relocates it. Confidence moves from an issuer's promise to material identity, to the accuracy of measurement, to coordination among the issuers who supply source material, and to the verification infrastructure on which users depend — the same kind of relocation that De Filippi et al. (2020) describe for blockchain systems. The coalition results are accordingly governance results. Who supplies source material, who controls updates, how verification standards are set and when an obsolete series is retired are coordination problems among issuers. The non-monotonic effect of coalition size (§5.2) means that admitting more contributors is not a reliable way to strengthen an authentication institution: depending on source geometry, added contributors can reduce the separability on which verification depends. Likewise, the collapse of {{n_elements}} raw markers to about {{d_eff_int}} effective dimensions shows that institutional complexity is not institutional resilience. Adding informationally redundant technical layers raises measurement and maintenance costs without a proportional gain in effective robustness, consistent with the view that the vulnerabilities of technological systems depend on how those systems are organized (Martin, 1996).

The physical-chaining null has an institutional reading as well. Inheriting predecessor material resembles institutional continuity, but it carries no memory unless predecessor information survives in a form that cannot be cheaply reproduced from the present state: physical inheritance is not automatically institutional memory. The absence of hysteresis and path dependence indicates that, in this specification, transitions are forced by loss of viability rather than delayed by switching costs, so lock-in arguments (Arthur, 1989; David, 1985) explain little of their timing.

For technology assessment the framework offers a forward-looking diagnostic rather than a calendar forecast (Carlsen et al., 2010; Guston & Sarewitz, 2002). For an incumbent authentication institution, an assessment can ask which cost ratio is moving fastest — synthesis, microfabrication, assay or verification — and map the expected trajectory onto the viability frontiers. When adversarial reconstruction is expected to cheapen faster than authorized updating, the model points to planned exit and to preparation of a successor architecture rather than to successive upgrades. When verification and issuer costs fall fastest, the incumbent remains viable and adaptation adds nothing. The framework identifies which architectures remain viable under which technological conditions; it does not predict whether societies will adopt, legitimize or abandon them.

### 7.6 PCPC as extreme test case

The interplanetary-federation reading makes the mechanism transparent — abundant bulk iron, distributed issuers, measurably different source metalloid chemistry (Hein et al., 2020; Ni et al., 2020; Wasson et al., 2021) — but removing it changes no proposition: source separation is abstracted in the generalized analysis. Material constitutional memory (M3b lineage surviving coalition turnover \(A_t \neq A_{t+1}\)) remains a secondary, non-load-bearing observation. Nothing about the model is cryptographic; the comparison with blockchain (Nakamoto, 2008) covers chronological linkage and tamper evidence only (Table 6), not consensus, replication, or append-only guarantees.

### 7.7 Limitations

Costs are normalized, not absolute; isotope-separation price data are thin and treated as sensitivity only. Verification infrastructure costs may differ dramatically across applications. The inclusion architecture's fabrication feasibility is asserted conditionally — micro-encapsulation of isotopically distinct particles in a metal matrix is plausible but unproven at mint scale, so the physical-lineage architecture remains partly theoretical. Measurement is modeled as multivariate normal; heavy-tailed assay error would soften all verification boundaries. Attacker and issuer behavior is simplified: single-parameterized adversaries, a cost-minimizing issuer, viability thresholds (\(\bar{c}_V, \bar{c}_I,\) loss tolerance) that are justified normalized levels — sensitivity-tested, but real issuers would set them institutionally. Trajectories T1–T4 are stylized parameter-space paths, not forecasts; no adoption-probability or calendar claims are made, and no actual monetary adoption is demonstrated or claimed. The \(c_{\mathrm{syn}}/V \approx 0.05\) frontier is model-dependent, not a universal threshold. The absence of hysteresis and path dependence is itself a property of this specification, not a general law. Extrasolar isotope distributions are unknown, and all "planet" language is demonstrative: no extrasolar fingerprint is claimed.

Several further limitations matter for a technology-and-society reading. The model does not represent institutional uptake, legitimacy or public acceptance: an architecture that is viable in cost terms may still fail socially, and an unviable one may persist for political reasons. User behavior is reduced to verification against a cost threshold, so heterogeneous users and unequal access to verification equipment are discussed (§7.5) but not modelled. Technology trajectories are scenarios, not forecasts. The measured meteorite data calibrate physical distinguishability only; they provide no evidence about future planetary economies, social adoption, governance outcomes or future costs, and real-world monetary adoption of physical-provenance authentication is not demonstrated.

## 8. Conclusion

We modelled authentication as a technology-contingent institution: a regime survives while adversarial reconstruction exceeds expected counterfeit gain and verification remains affordable, and technological progress moves the system across viability frontiers between qualitatively different authentication architectures. The test case — a physically chained provenance currency calibrated on measured meteorite fingerprint dispersions — yields the transferable results: chaining adds security only where predecessor information survives as structure; lineage-preserving chaining is a narrow delaying corridor, not a destination; correlated markers collapse the effective dimensionality, and coalition enlargement can accelerate expiration under some source geometries; and under attacker-favoring technological progress the optimal institutional response is exit, not succession. The framework is parameter-space forecasting, not calendar prediction: it says which institutions remain viable as fabrication and verification capabilities change, wherever they change. For societies that rely on authentication infrastructure, the practical lesson is that the architecture of authentication — and the decision to retire it — belongs within technology assessment.

**Propositions.** (A) An authentication regime is viable only while adversarial reconstruction cost exceeds expected counterfeit gain and verification is operationally affordable. (B) Technological progress can change the identity of the optimal authentication institution, not merely its security level. (C) Adaptive switching extends viability relative to a fixed architecture when progress is symmetric and switching costs are low; under defender-favoring progress it adds nothing because the incumbent remains viable; under attacker-favoring progress it is dominated by early exit. (D) Physical predecessor inheritance adds institutional value only when predecessor information survives in a form not cheaply reconstructible from the final state. (E) Every physical-provenance regime possesses a technological expiration frontier under sufficiently cheap synthesis — empirically, \(c_{\mathrm{syn}}/V \lesssim {{expiration_frontier}}\) bounds the last-surviving architecture's exit region.

## Declarations

**Funding.** This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

**Declaration of competing interest.** The author declares no competing interests.

**Data availability.** The empirical calibration uses publicly archived UCLA iron-meteorite datasets from the Astromaterials Data Repository (Astromat/IEDA; Wasson et al., 2021, and companion releases). Dataset DOIs, retrieval timestamps and checksums are listed in the acquisition ledger of the accompanying public repository. Processed intermediate data are regenerated by the repository pipeline. To preserve anonymized review, the repository link is given on the separate title page.

**Code availability.** All analysis code, simulations, figure and table scripts, tests and the reproduction Makefile are deposited in a public repository (link on the separate title page). Results are regenerated by `make all` followed by `make test`.

**Author contributions.** The CRediT author statement is provided on the separate title page.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the author used Devin (Cognition AI) in order to assist with simulation-code development and manuscript drafting. After using this tool, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.

## References

Abdallah, R., Şahinel, D., Adarve, O. A., & Monfort, D. (2026). Enhancing digital product passports with material fingerprinting and decentralized non-conformity signals: Application to critical raw materials. *Procedia Computer Science, 277*, 1051–1060.

Anand, A., Spitzer, F., Hopp, T., Windmill, R., Kruttasch, P., Burkhardt, C., Dauphas, N., Greenwood, R., Hofmann, B., Mezger, K., & Kleine, T. (2024). Isotopic evidence for a common parent body of IIG and IIAB iron meteorites. *Geochimica et Cosmochimica Acta, 382*, 118–127.

Arthur, W. B. (1989). Competing technologies, increasing returns, and lock-in by historical events. *The Economic Journal, 99*(394), 116–131.

Bennich, A. (2024). The digital imperative: Institutional pressures to digitalise. *Technology in Society, 76*, 102436. https://doi.org/10.1016/j.techsoc.2023.102436

Brandman, J., Sturm, L. D., White, J., & Williams, C. B. (2020). A physical hash for preventing and detecting cyber-physical attacks in additive manufacturing systems. *Journal of Manufacturing Systems, 56*, 202–212.

Carlsen, H., Dreborg, K. H., Godman, M., Hansson, S. O., Johansson, L., & Wikman-Svahn, P. (2010). Assessing socially disruptive technological change. *Technology in Society, 32*(3), 209–218. https://doi.org/10.1016/j.techsoc.2010.07.002

David, P. A. (1985). Clio and the economics of QWERTY. *The American Economic Review, 75*(2), 332–337.

De Filippi, P., Mannan, M., & Reijers, W. (2020). Blockchain as a confidence machine: The problem of trust & challenges of governance. *Technology in Society, 62*, 101284. https://doi.org/10.1016/j.techsoc.2020.101284

Fung, B. S. C., & Shao, E. (2016). Counterfeit quality and verification in a monetary exchange. *Economic Modelling, 52*, 13–25.

Gale, N. H., & Stos-Gale, Z. A. (2000). Lead isotope analyses applied to provenance studies. In E. Ciliberto & G. Spoto (Eds.), *Modern analytical methods in art and archaeology* (pp. 503–584). Wiley.

Garrard, R., & Fielke, S. (2020). Blockchain for trustworthy provenances: A case study in the Australian aquaculture industry. *Technology in Society, 62*, 101298. https://doi.org/10.1016/j.techsoc.2020.101298

Geels, F. W. (2002). Technological transitions as evolutionary reconfiguration processes: A multi-level perspective and a case-study. *Research Policy, 31*(8–9), 1257–1274.

Guston, D. H., & Sarewitz, D. (2002). Real-time technology assessment. *Technology in Society, 24*(1–2), 93–109. https://doi.org/10.1016/S0160-791X(01)00047-1

Hadjilambrinos, C. (1998). Technological regimes: An analytical framework for the evaluation of technological systems. *Technology in Society, 20*(2), 179–194. https://doi.org/10.1016/S0160-791X(98)00004-9

Hein, A. M., Matheson, R., & Fries, D. (2020). A techno-economic analysis of asteroid mining. *Acta Astronautica, 168*, 104–115.

Kennedy, Z. C., Stephenson, D. E., Christ, J. F., Pope, T. R., Arey, B. W., Barrett, C. A., & Warner, M. G. (2017). Enhanced anti-counterfeiting measures for additive manufacturing: Coupling lanthanide nanomaterial chemical signatures with blockchain technology. *Journal of Materials Chemistry C, 5*(37), 9570–9578.

Laatikainen, G., Mustak, M., & Hickman, N. (2025). Self-sovereign identity adoption: Antecedents and potential outcomes. *Technology in Society, 82*, 102859. https://doi.org/10.1016/j.techsoc.2025.102859

Li, F. G. N., Trutnevyte, E., & Strachan, N. (2015). A review of socio-technical energy transition (STET) models. *Technological Forecasting and Social Change, 100*, 290–305.

Longman, J., Veres, D., Ersek, V., Phillips, D. L., Chauvel, C., & Tamas, C. G. (2018). Quantitative assessment of Pb sources in isotopic mixtures using a Bayesian mixing model. *Scientific Reports, 8*(1), 6154.

Markard, J., Raven, R., & Truffer, B. (2012). Sustainability transitions: An emerging field of research and its prospects. *Research Policy, 41*(6), 955–967.

Martin, B. (1996). Technological vulnerability. *Technology in Society, 18*(4), 511–523. https://doi.org/10.1016/S0160-791X(96)00029-2

Meguerdichian, S., & Potkonjak, M. (2011). Device aging-based physically unclonable functions. In *Proceedings of the 48th Design Automation Conference* (pp. 288–289). ACM.

Mellal, M. A. (2020). Obsolescence – A review of the literature. *Technology in Society, 63*, 101347. https://doi.org/10.1016/j.techsoc.2020.101347

Nakamoto, S. (2008). *Bitcoin: A peer-to-peer electronic cash system*.

Nelson, J., & Gorichanaz, T. (2019). Trust as an ethical value in emerging technology governance: The case of drone regulation. *Technology in Society, 59*, 101131. https://doi.org/10.1016/j.techsoc.2019.04.007

Ni, P., Chabot, N. L., Ryan, C. J., & Shahar, A. (2020). Heavy iron isotope composition of iron meteorites explained by core crystallization. *Nature Geoscience, 13*(9), 611–615.

Nosal, E., & Wallace, N. (2007). A model of (the threat of) counterfeiting. *Journal of Monetary Economics, 54*(4), 994–1001.

Pappu, R., Recht, B., Taylor, J., & Gershenfeld, N. (2002). Physical one-way functions. *Science, 297*(5589), 2026–2030.

Perdana, A., Arifin, S., & Quadrianto, N. (2025). Algorithmic trust and regulation: Governance, ethics, legal, and social implications blueprint for Indonesia's central banking. *Technology in Society, 81*, 102838. https://doi.org/10.1016/j.techsoc.2025.102838

Pu, S., & Lam, J. S. L. (2023). The benefits of blockchain for digital certificates: A multiple case study analysis. *Technology in Society, 72*, 102176. https://doi.org/10.1016/j.techsoc.2022.102176

Redish, A. (2000). *Bimetallism: An economic and historical analysis*. Cambridge University Press.

Sargent, T. J., & Velde, F. R. (2002). *The big problem of small change*. Princeton University Press.

Scheibner, K. (2004). *Cost estimate for laser isotope separation for RIA* (Report No. UCRL-TR-207759). Lawrence Livermore National Laboratory. https://doi.org/10.2172/15014826

Shao, E. (2014). The threat of counterfeiting in competitive search equilibrium. *Journal of Economic Dynamics and Control, 47*, 168–185.

Sule, M.-J., Zennaro, M., & Thomas, G. (2021). Cybersecurity through the lens of digital identity and data protection: Issues and trends. *Technology in Society, 67*, 101734. https://doi.org/10.1016/j.techsoc.2021.101734

Wasson, J., Willis, J., Wai, C., & Kracher, A. (2021). *Data from "Origin of iron meteorite groups IAB and IIICD" by Wasson et al. (1980)* [Data set]. Astromat. https://doi.org/10.26022/IEDA/112040

Xiong, W., Schaller, A., Katzenbeisser, S., & Szefer, J. (2019). Dynamic physically unclonable functions. In *Proceedings of the 2019 Great Lakes Symposium on VLSI* (pp. 311–314). ACM.

Zhang, Y. (2019). *Blockchain of signature material combining cryptographic hash function and DNA steganography* (arXiv:1909.07914). arXiv.
