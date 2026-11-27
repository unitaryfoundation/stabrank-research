---
id: S3382
aliases: [S3382]
kind: theorem
title: Automatic full-hull parity coherence at gap at least 2 and universal degree-2 unit-modulus collapse on deep 3-cells
status: refereed
priority: archived
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2620, S2621, S3381, S3761, S3762, S3770, S3772, S3760, S3970, S3971, S3987, S4017, S3769, S4080]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S0001, S0004, S0041, S4141]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N84.md]
superseded_by:
tags: [Dicke, deep-3-cell, full-hull-coherence, unit-modulus-indicator, degree-2-collapse, round32]
statement_sha: 593f80d2b6bcae0d
---

## Statement

Let $T = \{l_1, l_2, l_3\} \subseteq H_{\mathrm{deep}}$ be an active deep 3-cell (or 3-element phantom-reduced core $T_{\mathrm{red}}$, [[S3160]]) with $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ and ordered valuations $e_1 = e_2 > e_3 \ge 1$ ([[S2401]]), and set $\delta := e_1 - e_3 \ge 1$. Then:
1. **(Automatic Full-Hull Linear-Parity Coherence $F_*(T) = F_*(T, a)$ Whenever $\delta = e_1 - e_3 \ge 2$):**
   Suppose $\delta = e_1 - e_3 \ge 2$ (so $e_1 = e_2 \ge e_3 + 2 \ge 3$). Then for any two points $x_0, x \in \Omega_T^\circ$, the relative linear parity $b(x) := (\lambda_{l_3}(x) \oplus \lambda_{l_1}(x)) \oplus (\lambda_{l_3}(x_0) \oplus \lambda_{l_1}(x_0)) \in \{0, 1\}$ satisfies $b(x) = 0$ for all $x \in \Omega_T^\circ$. Consequently, whenever $\delta \ge 2$:
   - Both $\lambda_{l_2} \oplus \lambda_{l_1}$ and $\lambda_{l_3} \oplus \lambda_{l_1}$ are constant across $100\%$ of the full in-layer hull $F_*(T) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ ($\Omega_T^\circ$ has only a single parity stratum $\Omega_T^\circ = \Omega_{T,a}^\circ$, $F_*(T) = F_*(T, a)$, and $r_{\lambda,\mathrm{rel}}(T, F_*(T)) = 0$);
   - On the full hull $F_*(T)$ itself (with zero parity splitting), $P_T^{\ne 0}|_{F_*(T)} \equiv 1$ has degree $0$ whenever $e_3 \ne 2$, and $|\operatorname{supp}_{F_*(T)}(P_T^{\ne 0})| \ge \frac{1}{4}|F_*(T)| = 2^{d_*(T) - 2}$ when $e_3 = 2$.
2. **(Exact Nullvector Classification on $\Omega_{T,a}^\circ$ and Universal Degree-$\le 2$ Collapse of $P_T^{\in \mu_4}$ on $F_*(T, a)$ Across All $\delta \ge 1$):**
   For every active deep 3-cell ($e_1 = e_2 > e_3 \ge 1$, across all gaps $\delta \ge 1$) and every non-empty parity sub-hull $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($= F_*(T)$ when $\delta \ge 2$):
   - **(a) If $e_1 = e_2 > e_3 \ge 2$:** $\mathcal{N}_{\mu_4}(T, a) = \mathcal{N}_{\varpi^{-1}}(T, a) = \{(0, 0)\}$, so $\hat{q}_{12}(x) = \hat{q}_{13}(x) = 0$ and $\tau_{l_j}(x) = \tau_{l_j}(x_0)$ ($j = 1, 2, 3$) for all $x \in \Omega_{T,a}^\circ$, all three individual linear parities $\lambda_{l_1}, \lambda_{l_2}, \lambda_{l_3}$ are constant across $100\%$ of $F_*(T, a)$ ($r_\lambda(T, F_*(T, a)) = 0$), and $P_T^{\in \mu_4}|_{F_*(T,a)} = P_T^{\in R^\times}|_{F_*(T,a)} = (1 \oplus \hat{q}_{12})(1 \oplus \hat{q}_{13})$.
   - **(b) If $e_1 = e_2 \ge 2$ and $e_3 = 1$:** $\mathcal{N}_{\varpi^{-1}}(T, a) = \{(0, 0), (0, 1)\}$, so across $100\%$ of $F_*(T, a)$, $P_T^{\in R^\times}|_{F_*(T,a)}(x) = 1 \oplus \hat{q}_{12}(x)$ has algebraic degree at most $2$.
   - **(c) Universal Degree-$\le 2$ Branch A / Branch B Collapse on Every Subflat $F \subseteq F_*(T, a)$:** For every affine subflat $F \subseteq F_*(T, a)$ of dimension $d = \dim F \ge 1$ containing $x_0 \in \Omega_{T,a}^\circ$ (across all $e_1 = e_2 > e_3 \ge 1$, including $\delta = 1$):
     - **Branch A ($\hat{q}_{12}|_F \not\equiv 0$):** $\deg_{\mathbb{F}_2}(\hat{q}_{12}|_F) \le 2$ and $|\operatorname{supp}_F(\hat{q}_{12})| \ge 2^{d - 2} = \frac{1}{4}|F|$ is disjoint from $\Omega_{T,a}^\circ$ (and lies $100\%$ inside $F \cap (U_{\le T_*} \cup \operatorname{Ov}_4(H))$ whenever $e_1 \ge 3$);
     - **Branch B ($\hat{q}_{12}|_F \equiv 0$):** On $F$, $\Sigma_T(x) = \hat{q}_{13}(x) c_{l_3}\zeta_{13}^*$ depends only on $\hat{q}_{13}|_F$, so $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 2$ and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{d - 2} = \frac{1}{4}|F|$.
3. **(Unsplit Full-Hull $F_*(T)$ Collapse of $P_T^{\in \mu_4}$ at $\delta = 1$):**
   On any affine subflat $F \subseteq F_*(T)$ containing $x_0 \in \Omega_T^\circ$ at $\delta = 1$, in Branch B of [[S3202]] ($\Phi_{123}|_F \equiv 0$), $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 3$ and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 3} = \frac{1}{8}|F|$.

## Description

Proves two major sharpenings of `S2981(4)` and `S3202` for active deep 3-cells $T = \{l_1, l_2, l_3\}$ ($e_1 = e_2 > e_3 \ge 1$): first, whenever the valuation gap satisfies $\delta = e_1 - e_3 \ge 2$, the difference equation $2q\, c_{l_2}\zeta_{12}^* + (1 - i^b(-1)^{q'})c_{l_3}\zeta_{13}^* \in \varpi R$ cannot have $b = 1$ (since $2 - e_1 < 1 - e_3 \le 0 < 1$), so $\Omega_T^\circ$ has only a single parity stratum ($F_*(T) = F_*(T, a)$) with zero parity splitting; second, on every subflat $F \subseteq F_*(T, a)$ across all $\delta \ge 1$ (including $\delta = 1$), the Branch A / Branch B $\hat{q}_{12}$-dichotomy collapses the effective degree of the phantom-immune indicator $P_T^{\in \mu_4}|_F$ from $4$ (or $3$ in `S3202`) down to at most $2$.

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 3, Theorem 3.1) and verified exhaustively across $2{,}560$ $\delta \ge 2$ configurations and $3{,}840$ strata in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 3).

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07); every step checked. Remark: (1),(2) checked; (3) on S3202 atoms; bundles three theorems
- 2026-10-30 attacks/round35-repair/recard-35-report.md: the citation of S2981(4) is covered by S3770, S3772; sealed and route clauses agree here; refereed stands.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2980 re-pointed to S3760, S3861; uses edge only, no citation in text.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: the parenthesis needs the deletion identity only, no rank clause is used, and S3164 gives the indicator definition only.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: clause (3) uses only Branch B at $\delta=1$, and sealed and successor $\Phi_{123}$ agree; the sealed text cites S3202 only to name the branch.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: lock in route Thm 3.1(1) re-pointed to S3769; for a reduced core rerun its proof on $g_{T_{\mathrm{red}}}^H=1$ from S3971(3).
- 2026-10-30 attacks/round36-referee/Z1-report.md: only the profile, now S4080(1).
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 07 of round 32 never cites S2420, and this card has no layer count; edge dropped.
- 2026-10-30 attacks/round36-referee/Z7-report.md: route 07 of round 32 never names S2784; the leader lock is S3769 and the rest is proved directly.
- 2026-10-30 Conclusions of S2842 unchanged in S4156; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N84.md`): Minor. All clauses check directly, including the $b=1$ valuation contradiction at $\delta\ge2$. The route cites S2801(1), S2981(4), S3202; the successors S3769, S3770, S3772, S4017 in `uses` do that work. |
- 2026-10-31 Per attacks/round36-referee/referee-N84.md, these are listed and never invoked; S2341, also unused, is left to the repair agents.
- 2026-10-31 Listed, never invoked (referee N84); the quarter bound is the minimum distance of degree 2; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
