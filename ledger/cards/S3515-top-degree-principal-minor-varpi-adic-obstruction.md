---
id: S3515
title: Top-degree principal-minor varpi-adic clearing obstruction for Walsh Dicke decompositions
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N110.md]
priority: archived
tags: [Dicke, 2-adic, stabilizer-rank, walsh-hadamard, full-support]
uses: [S3502, S3506, S4285]
related: [S1481, S2107, S2545, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: fff9833ad11522de
---

## Statement

Let $\alpha F_{B,k}(z) = \sum_{j=1}^{M'} \beta_j \hat{\tau}_j(z)$ be any cleared $\mathbb{Z}[i]$-linear full-support decomposition on $\mathbb{F}_2^n$ with $\min_j v_\varpi(\beta_j) = 0$ and clearing depth $D := v_\varpi(\alpha) \le D_{\mathrm{fs}}(M')$. Then for every $k$-subset $S \in \binom{[n]}{k}$:
1. (Active Donor Requirement): There exists at least one term $j \in \{1, \dots, M'\}$ with $[z^S] \hat{\tau}_j \ne 0$ satisfying
   $$
   v_\varpi(\beta_j) - \mathrm{rk}_{\mathbb{F}_2}\big(M^{(j)}_{S,S}\big) \le D = v_\varpi(\alpha).
   $$
2. (Ultrametric Pairwise Cancellation for Non-Zero Minors): If any term $j$ has $[z^S] \hat{\tau}_j \ne 0$ and $v_\varpi(\beta_j) - \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S}) < D$, then there must exist at least two distinct terms $j_1 \ne j_2$ attaining the exact same minimum valuation $v_\varpi(\beta_{j_1}) - \mathrm{rk}_{\mathbb{F}_2}(M^{(j_1)}_{S,S}) = v_\varpi(\beta_{j_2}) - \mathrm{rk}_{\mathbb{F}_2}(M^{(j_2)}_{S,S}) < D$ whose leading $\varpi$-adic digits cancel modulo $\varpi$.
3. (Isotropic Principal-Minor Condition): A term $j$ can achieve $[z^S] \hat{\tau}_j \ne 0$ with $\mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S}) = 0$ if and only if $S$ is an isotropic subset of $M^{(j)}$ ($M^{(j)}_{S,S} = 0$) and $\hat{\tau}_j$ restricted to $\mathbb{F}_2^S \times \{0\}$ equals the alternating parity character $(-1)^{|u|}$.

## Proof

Apply the non-Archimedean ultrametric valuation $v_\varpi$ on $\mathbb{Z}[i]$ to the identity $\alpha (-2)^k i^{q_B(\mathbf{1}_S)} = \sum_{j=1}^{M'} \beta_j ([z^S] \hat{\tau}_j)$ of `S3514`, where $v_\varpi(\mathrm{LHS}) = D + 2k$ and each non-zero summand has $v_\varpi = v_\varpi(\beta_j) + 2k - \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S})$. Claim 3 is `S3506` Claim 3.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: ultrametric minimum argument verified; $D_{\mathrm{fs}}$ defined only in the route
- 2026-10-29 spurious `uses` entries removed: S0420, S2323 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N110.md`): Minor. All three clauses follow from the ultrametric on the S3514 display and S3506(3). Only slip: $D_{\mathrm{fs}}(M')$ is defined in no card; that hypothesis is unused and need only be read as $\alpha\ne0$. |
- 2026-10-31 Round 36: needs only the display and valuations of S3514(2), unchanged in S4285; re-pointed; attacks/round36-referee/Y12-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
