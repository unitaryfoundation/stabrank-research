---
id: S3332
title: General Tiered 2+2 to 2+1+1 Even-Cell Unit-Pivot Cascade
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, even-cell-cascade, 6-cell, phase-locking, clifford-hierarchy]
uses: [S3002, S3660, S3662, S3664, S3668]
related: [S3330, S3335, S4345, S4346]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4345
statement_sha: 097694e813eb3f2c
---

## Statement

Let $T = \{l_1, \dots, l_{2m}\} \subset [L]$ ($m \ge 2$) be a deep $2m$-cell on $\Omega_T^\circ = \bigl(\bigcap_{j=1}^{2m} H_{l_j}\bigr) \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{2m+1}(H_{\mathrm{deep}})\bigr)$ whose valuations are tiered either as:
- **Cascade Type A (`Type (2 + 1 + ... + 1)`):** $e_1 = e_2 > e_3 > e_4 > \dots > e_{2m} \ge e_{\mathrm{sh}} + 3$; or
- **Cascade Type B (`Type (2 + 2 + ... + 2)`):** $e_{2r-1} = e_{2r}$ for $r = 1, \dots, m$ with $e_1 > e_3 > \dots > e_{2m-1} \ge e_{\mathrm{sh}} + 3$.

Then:
1. **Recursive Unit-Pivot Collapse (Type A):** By induction on $j = 3, \dots, 2m$ via `S3320`, on each realized multi-stage branch $b = (b_1, \dots, b_{2m-2})$ the relative phases $\tau_{l_j}(x) = \zeta_{j-1,j}^{(b)}\tau_{l_{j-1}}(x)$ ($\zeta_{j-1,j}^{(b)} \in \mu_4$) are locked, the effective coefficient $\tilde{c}_{1\dots 2m}^{(b)}$ lies in $\varpi^{-e_{\mathrm{sh}}} R$, the branch parity map $b \mapsto a(b) \in \mathbb{F}_2^{2m-1}$ is injective, and the shift sum collapses to a single unit-coefficient linear combination $\Delta_{T,b}(x) = D_{T,b}\,\tau_{l_{2m}}(x)$ over $\mu_4 \subset R^\times$.
2. **Pairwise Reduction to Cascade Type A (Type B):** On each intra-pair branch $b = (b_1, \dots, b_m) \in \{1, 2\}^m$, each pair $\{l_{2r-1}, l_{2r}\}$ collapses to a single effective piece $c_{2r-1,2r}^{(b_r)}\tau_{l_{2r-1}}(x)$, reducing the $2m$-cell to an $m$-component congruence of lower-tier Type $(2+1+\dots+1)$ or $(2+2+\dots)$ whose shift identity again has coefficients in $\mu_4 \subset R^\times$.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Unverifiable: cascade Types A/B are not route Thm 4.3
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; cascade Types A/B are not route Thm 4.3 and no induction exists.
- 2026-10-31 attacks/round38-prove/P03-report.md: Type A is proved as S4345; Type B index misses slices and the effective-type claim fails by an S3688 example, true core S4346.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q05.md` confirmed the rejection of the sealed text.
