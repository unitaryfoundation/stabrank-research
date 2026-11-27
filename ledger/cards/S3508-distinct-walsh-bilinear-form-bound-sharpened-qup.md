---
id: S3508
title: Distinct Walsh bilinear-form bound M_distinct <= M and sharpened QUP span dimension
kind: proposition
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N97.md]
priority: archived
tags: [Dicke, stabilizer-rank, walsh-hadamard, qup, bilinear-form]
uses: [S2324, S3507, S4260]
related: [S2240, S2241, S2545, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 0d2cd570c2d1c39e
---

## Statement

Let $|D^n_k\rangle = \sum_{l=1}^M c_l |s_l\rangle$ be any rank-$M$ stabilizer decomposition and let $H^{\otimes n} D_B |D^n_k\rangle = \sum_{j=1}^{M'} \tilde{c}_j |\tau_j\rangle$ ($M' = \sum_{l=1}^M 2^{t_l(B)} \le 2M - 1$) be its Simultaneous Full-Support Reduction (`S2323`). Then:
1. All $2^{t_l(B)}$ full-support states $|\tau_{l,\kappa}\rangle$ ($\kappa \in K_l$) arising from computational-basis piece $l$ share the exact same symmetric bilinear form $M^{(l)} = G_l (G_l^T (Q_l + B) G_l)^{-1} G_l^T \in \mathrm{Sym}_n(\mathbb{F}_2)$ (differing only in their linear phases).
2. Consequently, the number of distinct bilinear forms among the $M' \le 2M - 1$ full-support Walsh states is at most $M$, and the relative bilinear span
   $$
   \mathcal{V}_M := \mathrm{span}_{\mathbb{F}_2}\big\{M^{(j)} - M^{(1)} : 1 \le j \le M'\big\} = \mathrm{span}_{\mathbb{F}_2}\big\{M^{(l)} - M^{(1)} : 2 \le l \le M\big\}
   $$
   has dimension $d := \dim_{\mathbb{F}_2} \mathcal{V}_M \le M - 1$ (sharpening the bound $d \le 2M - 2$ in `S2324` by a factor of $2$).

## Proof

Immediate from `S3507` Claim 3, which proves that for each $l \in \{1, \dots, M\}$, all $2^{t_l(B)}$ subflat states $\hat{\tau}_{l,\kappa}$ ($\kappa \in K_l$) have bilinear form $M^{(l)}$ independent of $\kappa$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: immediate from S3507(3)
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Correct. $A_l$ is a disjoint union of the subflats, so $H_u^{\otimes n}D_Bs_l=\sum_\kappa\hat\tau_{l,\kappa}$, and the $\kappa$ factors are global phase times $(-1)^{z\cdot\kappa}$. Counting is then immediate. |
- 2026-10-31 Names the reduction of a nonzero target; the clause stands in S4260; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
