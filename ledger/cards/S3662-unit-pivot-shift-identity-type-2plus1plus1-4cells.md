---
id: S3662
aliases: [S3662]
kind: theorem
title: Unit-pivot shift identity on realized Type 2+1+1 branches at e_4 >= e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3660]
assumes: []
concludes: []
related: [S3324, S3085, S3086]
proofs: [attacks/round35-repair/succ-04-note.md#sec-1, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-23]
referees: [attacks/round36-referee/referee-N21.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus1plus1, shift-identity]
lean:
statement_sha: a48508bda36d7f68
---

## Statement

In the setting of S3660, let $(\zeta, \eta)$ be a realized branch, $\zeta_{34}$ and $\tilde{c}_{1234}$ as there, and $M := \varpi^{-e_{\mathrm{sh}}} R$. For $d = (d_{l_1}, \dots, d_{l_4}) \in K^4$ put
$$L(d) := d_{l_4} + \overline{\zeta_{34}}\bigl(d_{l_3} + \overline{\eta}(d_{l_1} + \zeta d_{l_2})\bigr).$$
Then $\sum_{j=1}^4 d_{l_j}\tau_{l_j}(x) = L(d)\,\tau_{l_4}(x)$ for every $x \in \Omega_{T,(\zeta,\eta)}^\circ$, and $L(d) = \tilde{c}_{1234} - L(c - d)$. Consequently: if all four $c_{l_j} - d_{l_j}$ lie in $M$ then $L(d) \in M$; and if $L(d) = 0$ and three of the four $c_{l_j} - d_{l_j}$ lie in $M$, then so does the fourth.

## Description

Successor of S3324, covering route Theorem 2.3 parts (1) and (3) and the integrality in part (2). All four coefficients of $L$ lie in $\mu_4 \subset R^\times$, which is why solving $L(d) = 0$ for any one variable loses no valuation.

What was wrong with S3324: its range $e_4 \ge e_{\mathrm{sh}} + 1$, where no $\tau_{l_4}$ lock exists; the claim "$d_{l_4} = \dots = \tilde{c}_{1234}^{(b)}$" under $d_{l_i} = c_{l_i}$ ($i \le 3$), which is off by $c_{l_4}$: the solved value is $-\overline{\zeta_{34}}\tilde{c}_{123} = c_{l_4} - \tilde{c}_{1234}$, of exact depth $e_4$, not in $M$. Throughout, the meaningful variable is $c - d$, not $d$: a shift that lowers the depth has $c_l - d_l \in M$, so $d_l \notin M$ for deep $l$.

Proof: the phase relations of S3660 express $\tau_{l_1}, \tau_{l_2}, \tau_{l_3}$ as $\mu_4$-multiples of $\tau_{l_4}$. $L$ is $K$-linear with $L(c) = \tilde{c}_{1234} \in M$, which gives the difference formula, and the unit coefficients give the two consequences.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 1.
- Route 04, Theorem 2.3 and equation (2.1); these need no correction.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3324.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N21.md`): Correct. Three phase relations of S3660 give the identity; $L$ is linear with $L(c) = \tilde{c}_{1234} \in M$ and coefficients in $\mu_4$, which gives both consequences. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
