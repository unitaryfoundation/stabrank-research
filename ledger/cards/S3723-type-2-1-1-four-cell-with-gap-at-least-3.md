---
id: S3723
aliases: [S3723]
kind: lemma
title: Type (2+1+1) 4-cell with gap at least 3 - top pair has constant ratio on the cell, effective shell e_3, pivot shift cancels
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2342, S3720]
assumes: []
concludes: []
related: [S3523, S2504, S3520]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round37-referee/referee-R11.md]
superseded_by:
tags: [4-cell, 01-depth, unit-pivot-shift, round35]
lean:
statement_sha: 6fac6c595343a82a
---

## Statement

Let $t=\sum_lc_ls_l\in R^{2^n}$ and let $\Omega_T\ne\emptyset$ be a realised cell with $T=\{l_1,l_2,l_3,l_4\}$ and depths $e_l=\max\{0,-v_\varpi(c_l)\}$ satisfying $e_{l_1}=e_{l_2}>e_{l_3}>e_{l_4}$ and $e_{l_1}-e_{l_3}\ge3$. For $j=1,2$ write $c_{l_j}=\varpi^{-e_{l_1}}\alpha_j$ and let $u_j\in\mu_4$ with $u_j\equiv\alpha_j\pmod{\varpi^3R}$. Then there is $\zeta\in\mu_4$ with $s_{l_1}=\zeta s_{l_2}$ on $\Omega_T$; the coefficient $c_{\mathrm{eff}}=c_{l_1}\zeta+c_{l_2}$ has $v_\varpi(c_{\mathrm{eff}})=-e_{l_3}$; and $u_1\zeta+u_2=0$, so $\varpi^{-e_{l_1}}(u_1s_{l_1}+u_2s_{l_2})=0$ on $\Omega_T$.

## Description

Successor of the surviving part of clause (1) of [[S3523]]. Dropped: the claim $e_{l_3}-e_{l_4}\in\{1,2\}$, which is not forced (note, Section 3, gives a cell with depths $(10,10,5,1)$, all ratios constant on a single point), and the words "on $W_T$", which are false (Example E of the note is a Type $(2+2)$ instance of the same failure). The bullet for $\delta_{13}\in\{1,2\}$ of the root only names a configuration and has no content. The last conclusion is the sense in which such a cell does not obstruct the unit-pivot shift of [[S3520]]. The ratio statement and the tie are in [[S2504]](1b); the pivot cancellation is the addition.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 3.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R11.md`): Correct. $d=e_{l_1}-e_{l_3}\ge3$ on $\Omega_T$ feeds [[S3720]]; ultrametric at a cell point gives $v(c_{\mathrm{eff}})=-e_{l_3}$; a sum of two $\mu_4$ elements with $v\ge3$ vanishes. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
