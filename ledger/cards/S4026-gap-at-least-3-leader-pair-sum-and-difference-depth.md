---
id: S4026
aliases: [S4026]
kind: theorem
title: Gap at least 3 on a deep 3-cell - antialigned leader pair and exact depth of the coefficient difference
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S4080]
assumes: []
concludes: []
related: [S2641, S2644, S3001]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round35-repair/W2-L-note.md#s2641]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [round35, deep-3-cell, valuation-gap, leader-pair]
lean:
statement_sha: cebb85dc4f631508
---

## Statement

In the setting of [[S2401]], let all pieces of $H_{\mathrm{deep}}$ be $\varpi^3$-normalized by [[S2342]](1), $c_l=\varpi^{-e_l}(1+\varpi^3r_l)$, and let $T=\{l_1,l_2,l_3\}\in\binom{H_{\mathrm{deep}}}3$ have $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, $e_1=e_2>e_3\ge e_{\mathrm{sh}}+1$, $\delta:=e_1-e_3\ge3$. Then $v_\varpi(c_{l_1}-c_{l_2})=-e_3$, and at every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ and for every $c_0\in K$:
$$\tau_{l_2}(x)=-\tau_{l_1}(x),\qquad(c_{l_1}-c_0)\tau_{l_1}(x)+(c_{l_2}-c_0)\tau_{l_2}(x)=(c_{l_1}-c_{l_2})\tau_{l_1}(x).$$

## Description

Clause 1 of S2641, which is correct (route 18 Theorem 2.1(1)). Repeated subtraction of common constants on $\{l_1,l_2\}$ therefore preserves the leader-pair sum; the route's iteration count $\lfloor\delta/3\rfloor$ is the number of $\varpi^3$ steps from depth $e_1$ down to at most $e_3+2$.

S2644(1) needs exactly the valuation statement. The card exists because S2641 is refuted on its clause 2 (S4027).

## Evidence

- Route 18, Theorem 2.1(1) and its proof.
- `attacks/round35-repair/W2-L-note.md`, section S4026-S4028.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S2641 clause 1.
- 2026-10-30 attacks/round36-referee/Z1-report.md: gap at least 3 phase, S4080(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. $\zeta_{12}=-1$ under normalization, S4080(2) gives anti-alignment; identity is algebra; strict ultrametric with $c_{l_3}\tau_{l_3}$ at $x$ gives $v_\varpi(c_{l_1}-c_{l_2})=-e_3$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
