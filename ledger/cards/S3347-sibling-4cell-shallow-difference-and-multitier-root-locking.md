---
id: S3347
title: Sibling 4-Cell Shallow Difference and Multi-Tier Root Locking
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N87.md]
priority: archived
tags: [gaussian-integers, coefficient-locking, sibling-locking, 4-overlap, 5-overlap, valuation-stratification]
uses: [S2240]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 1031e0125b8c5fe1
---

## Statement

Fix a $3$-stem $\{l_1, l_2, l_3\} \subseteq H_{\mathrm{deep}}$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 2$, and consider the family of sibling $4$-tuples $T(l_4) := \{l_1, l_2, l_3, l_4\}$ as $l_4$ ranges over $H_{\mathrm{deep}} \setminus \{l_1, l_2, l_3\}$ with $e_4 \le e_3$. Fix a joint stem phase state $\boldsymbol{\zeta}_{\mathrm{stem}} = (1, \zeta_2, \zeta_3)$ on $A_{123}$, and let
$$
\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}}) := c_{l_1} + \zeta_2 c_{l_2} + \zeta_3 c_{l_3}.
$$
Then:

1. **Exact Valuation Pinning of Surviving Siblings:** If a sibling pure $4$-cell $\Omega_{T(l_4)}^\circ$ has non-empty intersection with the stem phase atom $Q_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})$, then the valuation $e_4$ of $l_4$ is uniquely pinned by the $2$-adic valuation of $\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})$:
   $$
   e_4 = - v_{\varpi}(\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})) \qquad (\text{provided } -v_{\varpi}(\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})) \ge e_{\mathrm{sh}} + 1).
   $$
   In particular, **all surviving sibling $4$-cells $\Omega_{T(l_4)}^\circ$ over the same stem phase atom $Q_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})$ must lie in the exact same valuation shell $e_4 = e_*$**, and any sibling $l_4'$ with $e_{l_4'} \neq e_*$ has $\Omega_{T(l_4')}^\circ \cap Q_{123}(\boldsymbol{\zeta}_{\mathrm{stem}}) = \emptyset$.

2. **Sibling Shallow-Difference Lock:** If two distinct siblings $l_4 \neq l_4'$ (necessarily with $e_{l_4} = e_{l_4'} = e_*$) both have non-empty pure $4$-cells on $Q_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})$ with fourth-unit relative phases $\zeta_4$ and $\zeta_4'$ respectively, then their coefficients satisfy the sibling difference lock
   $$
   \zeta_4 c_{l_4} - \zeta_4' c_{l_4'} \in \varpi^{-e_{\mathrm{sh}}} R \iff \zeta_4 \tau_{l_4} \equiv \zeta_4' \tau_{l_4'} \pmod{\varpi^{e_* - e_{\mathrm{sh}}}}.
   $$
   Furthermore, on the $5$-way intersection $A_{123 l_4 l_4'} \cap Q_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})$, any point $x$ where $u_{l_4}(x)/u_{l_1}(x) \equiv \zeta_4$ and $u_{l_4'}(x)/u_{l_1}(x) \equiv -\zeta_4'$ has $\zeta_4 c_{l_4} + (-\zeta_4') c_{l_4'} \in \varpi^{-e_{\mathrm{sh}}} R$, so the pair $\{l_4, l_4'\}$ self-cancels and $x$ cannot belong to a pure $5$-cell $\Omega_{\{l_1, l_2, l_3, l_4, l_4'\}}^\circ$ unless the stem itself is already locked ($\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}}) \in \varpi^{-e_{\mathrm{sh}}} R$).

## Proof Summary

By `S3345`, any point $x \in \Omega_{T(l_4)}^\circ \cap Q_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})$ satisfies $\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}}) + \zeta_4 c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R$. Since $v_{\varpi}(\zeta_4 c_{l_4}) = -e_4 \le -(e_{\mathrm{sh}} + 1)$ while every element of $\varpi^{-e_{\mathrm{sh}}} R$ has valuation $\ge -e_{\mathrm{sh}} > -e_4$, the ultrametric strict triangle inequality forces $v_{\varpi}(\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}})) = v_{\varpi}(\zeta_4 c_{l_4}) = -e_4$. Subtracting the locks $\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}}) + \zeta_4 c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R$ and $\kappa_{123}(\boldsymbol{\zeta}_{\mathrm{stem}}) + \zeta_4' c_{l_4'} \in \varpi^{-e_{\mathrm{sh}}} R$ for two surviving siblings $l_4, l_4'$ immediately gives $\zeta_4 c_{l_4} - \zeta_4' c_{l_4'} \in \varpi^{-e_{\mathrm{sh}}} R$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05); every step checked. Remark: elementary and correct; differs from route Thm 3.3 but self-contained
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: its one citation is S3345(1), which is S2240(1), with no depth floor used, so `uses` becomes [S2240].
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2955 in uses with no mention in the text, likely drop.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3060 entry dropped; proof is elementary and never invokes S3060 or S3061.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Minor. Sealed clauses differ from pointer's Theorem 3.3; the card's two-line Proof Summary proves them from S2240(1). Here $\tau_l$ means coefficient unit, clashing with the phase $\tau_l$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
