---
id: S3724
aliases: [S3724]
kind: lemma
title: Type (2+2) 4-cell with step at least 2 - top pair has constant ratio on the cell and the pivot shift cancels
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2342, S3720]
assumes: []
concludes: []
related: [S3523, S3089, S3520]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round37-referee/referee-R11.md]
superseded_by:
tags: [4-cell, 01-depth, unit-pivot-shift, round35]
lean:
statement_sha: 9fe97d5ca7b65018
---

## Statement

Let $t=\sum_lc_ls_l\in R^{2^n}$ and let $\Omega_T\ne\emptyset$ be a realised cell with $T=\{l_1,l_2,l_3,l_4\}$ and depths $e_l=\max\{0,-v_\varpi(c_l)\}$ satisfying $e_{l_1}=e_{l_2}=e\ge3$, $e_{l_3}=e_{l_4}$, $e-e_{l_3}\ge2$. For $j=1,2$ write $c_{l_j}=\varpi^{-e}\alpha_j$ and let $u_j\in\mu_4$ with $u_j\equiv\alpha_j\pmod{\varpi^3R}$. Then there is $\zeta\in\mu_4$ with $s_{l_1}=\zeta s_{l_2}$ on $\Omega_T$ and $u_1\zeta+u_2=0$, so $\varpi^{-e}(u_1s_{l_1}+u_2s_{l_2})=0$ on $\Omega_T$.

## Description

Successor of the surviving part of clause (2) of [[S3523]]. The conclusion is on $\Omega_T$, not on $W_T$: Example E of the note is a linearly independent decomposition of a $0/1$ vector with a cell of this type, depths $(4,4,1,1)$, where the ratio is $(-1)^{q_0}$ on $W_T$. The route's proof goes through the false $d=2$ case of [[S3521]](3). The step that works: the lower pair is two units at one shell, so it contributes one extra valuation, and the top pair cancels at $d=\delta+1\ge3$ (or $d=e$ if $e_{l_3}=0$), where [[S3720]] applies. The bullet for $\delta=1$ of the root only names a configuration.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 3.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R11.md`): Correct. The lower pair gains one valuation, or is integral if $e_{l_3}=0$, so $d\ge3$ in both cases and [[S3720]] applies. The boundary $\delta=2$, $e=3$ checked by hand. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
