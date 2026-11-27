---
id: S3086
title: "Horizontal Leader-Component Fusion and General Triangular 2-3 Hypergraph Elimination"
kind: theorem
status: refereed
priority: archived
tags: [dicke-state, stabilizer-rank, component-collapse, leader-component-fusion, triangular-hypergraph]
uses: [S0001, S0041, S0164, S2681, S2682, S3085, S2342, S3750, S3926, S4117]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove horizontal leader-component fusion and general triangular 2-3 hypergraph pivot elimination with unit pivots."}
referees: [attacks/round35-repair/referee-R15.md]
statement_sha: 624715d9c0525a0b
---

## Statement

Fix an integer cutoff $e_{\mathrm{cut}} \ge 0$ and let $T = \{l_1, l_2, l_3\}$ be a deep 3-cell ($e_1 = e_2 > e_3 \ge e_{\mathrm{cut}} + 3$) locked on branch $b \in \{1, 2, 3, 4\}$ with phase units $\zeta_b, \eta_b \in \mu_4$ on $\Omega_{T, b}^\circ$ (Theorem `S3081`).

1. **Horizontal Leader-Component Fusion Rule:** Suppose $l_1$ and $l_3$ already belong to shifted components $\widehat{\mathcal{K}}(l_1), \widehat{\mathcal{K}}(l_3)$ whose shifts $d_{l_1}, d_{l_3}$ satisfy $c'_{l_1} = c_{l_1} + d_{l_1} \in \varpi^{-e_{\mathrm{cut}}} R$ and $c'_{l_3} = c_{l_3} + d_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$, while $l_2$ lies in a **distinct** component $\widehat{\mathcal{K}}(l_2) \notin \{\widehat{\mathcal{K}}(l_1), \widehat{\mathcal{K}}(l_3)\}$. Defining the fused shift on $l_2$ (and propagating to $u \in \widehat{\mathcal{K}}(l_2)$ via $d_u = \zeta_{l_2, u} d_{l_2}$) by
   $$d_{l_2} := -\overline{\zeta_b}\big(d_{l_1} + \eta_b d_{l_3}\big)$$
   achieves:
   - **Exact Zero Discrepancy on $\Omega_{T, b}^\circ$:** $\Delta_{T, b}(x) = \sum_{j=1}^3 d_{l_j}\tau_{l_j}(x) \equiv 0$ on $\Omega_{T, b}^\circ$;
   - **Zero-Loss Integrality on $\widehat{\mathcal{K}}(l_2)$:**
     $$c'_{l_2} = c_{l_2} + d_{l_2} = \overline{\zeta_b}\eta_b\,\tilde{c}_{l_3}^{(b)}(l_1, l_2) - \overline{\zeta_b}\big(c'_{l_1} + \eta_b c'_{l_3}\big) \in \varpi^{-e_{\mathrm{cut}}} R.$$
2. **General Triangular 2–3 Hypergraph Elimination:** More generally, let $\mathcal{H}_{2,3}$ be any sub-hypergraph of 2-cell locking edges ($e_{\mathrm{diff}} \ge e_{\mathrm{cut}} + 2$, weight $c_u + \zeta_{uv} c_v \in \varpi^{-e_{\mathrm{cut}}} R$) and 3-cell branch hyperedges ($e_3 \ge e_{\mathrm{cut}} + 3$, weight $c_{l_3} + \overline{\eta_b}(c_{l_1} + \zeta_b c_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R$) admitting a **triangular pivot ordering** $(e_1, p_1), \dots, (e_M, p_M)$ where each step $m$ selects a hyperedge $e_m$ containing at least one fresh piece $p_m \notin \bigcup_{j < m} e_j$. Because every coefficient in every 2-cell and 3-cell linear relation is a fourth root of unity in $\mu_4 \subset R^\times$, solving successively for $d_{p_m}$ along the triangular ordering produces shifts $d_l$ such that $\Delta_e(x) \equiv 0$ on every hyperedge $e \in \mathcal{H}_{2,3}$ and $\tilde{c}_l = \varpi^{e_{\mathrm{cut}}}(c_l + d_l) \in R$ for all $l \in \bigcup_{m=1}^M e_m$ with **zero valuation loss**.

## Proof Sketch

Because $\zeta_b, \eta_b \in \mu_4 \subset R^\times$ are Gaussian units on all four branches $b \in \{1, 2, 3, 4\}$, the linear relation $\overline{\eta_b} d_{l_1} + \overline{\eta_b}\zeta_b d_{l_2} + d_{l_3} = 0$ has unit coefficients in $R^\times$ for **all three** variables $(d_{l_1}, d_{l_2}, d_{l_3})$. Solving for $d_{l_2}$ when $d_{l_1}, d_{l_3}$ are already fixed gives $d_{l_2} = -\overline{\zeta_b}(d_{l_1} + \eta_b d_{l_3})$, and substituting $d_{l_j} = c'_{l_j} - c_{l_j}$ expresses $c'_{l_2}$ as an $R^\times$-linear combination of $\tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{cut}}} R$, $c'_{l_1} \in \varpi^{-e_{\mathrm{cut}}} R$, and $c'_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R$. Inducting along any triangular pivot ordering of 2-edges and 3-hyperedges proves (2).

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3086).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Minor. Both clauses are unit-coefficient algebra, checked directly. Route 7.1(2) is narrower than sealed clause 2; repair: set extra fresh pieces to $c'=0$ and read $e_{\mathrm{sh}}=e_{\mathrm{cut}}$. |
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: S3081 replaced by S3750, S2342 (R15), so the card escapes the taint of S3081.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: re-pointed (R15 Minor, yes), S3085 stays; shifts use $c'=c+d$, opposite to S3920, admissible wherever $d$ is constant on 2-cell edges.
- 2026-10-30 attacks/round36-referee/Z1-report.md: route 40 section 7 cites neither; unit-coefficient algebra on S3750 phases.
- 2026-10-30 attacks/round36-referee/Z4-report.md: uses the cutoff setting of S2643, unchanged in S4117.
- 2026-10-30 Round 36: route 40 sections 6, 7 never cite S2683; edge dropped; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
