---
id: S3323
title: Mutual Exclusivity of Pure 3-Cells and Type 2+1+1 4-Cells and Fourth-Piece Star Collapse
kind: proposition
status: deprecated
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus1plus1, fourth-piece-star, shallow-congruence]
uses: [S3660, S3661, S3925, S3928, S3664, S3667]
related: [S3324, S3330, S4344, S3663]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4344
statement_sha: 4b7d2df32c2b9a81
---

## Statement

Let $l_1, l_2 \in H_{=e_1}$ with $e_1 \ge e_{\mathrm{sh}} + 4$ and let $l_3 \in H_{=e_3}$ with $e_1 > e_3 \ge e_{\mathrm{sh}} + 3$. Fix a Stage-1 branch $b_1 \in \{1, 2\}$ on which $c_{l_1} + \zeta_{b_1} c_{l_2} = \varpi^{-e_3} v_{b_1}$ ($v_{b_1} \in R^\times$).

1. **Mutual Exclusivity on the Primary Stage-2 Branch ($b_2 = 1$):** Set $\tilde{c}_{123}^{(b_1, 1)} = c_{l_3} + \overline{\eta_{(b_1, 1)}}(c_{l_1} + \zeta_{b_1} c_{l_2})$ where $\eta_{(b_1, 1)} u_{l_3} \equiv i v_{b_1} \pmod 2$. Let $-e_* = v_\varpi(\tilde{c}_{123}^{(b_1, 1)}) \le e_3 - 2$.
   - If $e_* \le e_{\mathrm{sh}}$, then $\{l_1, l_2, l_3\}$ is a realized pure 3-cell on branch $b_1$ (`S3083`), and **no** $l_4 \in H_{\ge e_{\mathrm{sh}}+1}$ can form a realized Type $(2+1+1)$ 4-cell $\{l_1, l_2, l_3, l_4\}$ on branch $(b_1, 1)$.
   - If $e_* \ge e_{\mathrm{sh}} + 1$, then $\{l_1, l_2, l_3\}$ is **not** a realized pure 3-cell on branch $b_1$ ($\Omega_{\{l_1, l_2, l_3\}, b_1}^\circ \cap \Lambda_k = \emptyset$), and any $l_4$ extending $\{l_1, l_2, l_3\}$ on branch $(b_1, 1)$ must lie solely in shell $H_{=e_*}$.
2. **Secondary Stage-2 Branch ($b_2 = 2$):** A secondary branch $b_2 = 2$ with $\eta_{(b_1, 2)} = i\eta_{(b_1, 1)}$ has $v_\varpi(\tilde{c}_{123}^{(b_1, 2)}) = -(e_3 - 1)$, so any $l_4$ extending $\{l_1, l_2, l_3\}$ on branch $(b_1, 2)$ must lie in shell $H_{=e_3 - 1}$.
3. **Fourth-Piece Star Collapse:** For fixed $(l_1, l_2, l_3)$ and fixed branch $b = (b_1, b_2)$, let $\mathcal{S}_b^{(4)}(l_1, l_2, l_3)$ be the set of all $l_4 \in H_{=e_4}$ such that $\{l_1, l_2, l_3, l_4\}$ is realized on branch $b$. For any $l_4, l_4' \in \mathcal{S}_b^{(4)}(l_1, l_2, l_3)$, there exists $\xi_{4,4'} = \overline{\zeta_{34}}\zeta_{34}' \in \mu_4$ such that
   $$
   c_{l_4'} - \xi_{4,4'} c_{l_4} = \xi_{4,4'}\tilde{c}_{1234}^{(b)}(l_4) - \tilde{c}_{1234}^{(b)}(l_4') \in \varpi^{-e_{\mathrm{sh}}} R.
   $$
   Hence all $l_4 \in \mathcal{S}_b^{(4)}(l_1, l_2, l_3)$ lie in the **same shallow-congruence equivalence class** $\mathcal{C} \in \mathrm{Cl}_{\mathrm{sh}}(H_{=e_4})$ (`S3089`).

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Overclaimed: 1a turns a necessary condition into "realized"; rest fine
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; clause 1 defines $\eta$ by a wrong mod-2 congruence, 1a overclaims; clause 3 is S3663.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3083 to S3925, S3089 to S3928, S3664, S3667.
- 2026-10-31 attacks/round38-prove/P03-report.md: sealed $\eta$ lies in the wrong class and clause 1b fails literally by an explicit example; clauses 1, 2 corrected in S4344, clause 3 is S3663.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q06.md` confirmed the rejection of the sealed text.
