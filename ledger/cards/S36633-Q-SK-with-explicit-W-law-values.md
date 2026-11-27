---
id: S36633
aliases: [S36633]
kind: question
title: Q-SK with explicit values - do survival counts plus the per-map Kraft dichotomy, with W-law values defined on product-bra maps and value 1 elsewhere, force m^(1+eps) members of any configuration for W_m (x) W_m (corrected S36593)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0030, S35900, S36590, S36630]
assumes: []
concludes: []
related: [S36593, S36631, S36634, S36594, S1125, S0338, S35783]
proofs: []
referees: []
superseded_by:
tags: [second-layer, W-state, survival-count, NORM-BASED, open, round55]
lean:
statement_sha: 4df828e58b1a1337
---

## Statement

Let $|A|=|B|=m$, $\psi=W_A\otimes W_B$ and $\mathcal M=\mathcal M(1,3)$ on $A\cup B$ as in [[S36590]]. For $\mathcal L\in\mathcal M$ with $\mathcal L\psi\ne0$ define $v(\mathcal L)$ as follows. If $\mathcal L=\langle b|_X$ is a product of single-qubit stabilizer bras (no projector), let $p_A=|A\setminus X|$ when no letter on $X\cap A$ is $\langle1|$ and $p_A=0$ otherwise, define $p_B$ likewise, and put $v(\mathcal L)=\max(1,\lceil p_A/2\rceil,\lceil p_B/2\rceil)$. For every other $\mathcal L$ put $v(\mathcal L)=1$. Call a finite multiset $T$ of stabilizer states on $A\cup B$ *admissible* if for every such $\mathcal L$, with $T_{\mathcal L}=\{s\in T:\mathcal Ls\ne0\}$: (SV) $|T_{\mathcal L}|\ge v(\mathcal L)$; and (PMK) for every cut $S$ of the uncontracted qubits and every $\rho\ge0$, with $\ell$, $h$, $R$ as in [[S36630]], if $h\ge1$ then $\ell\ge v(\mathcal L)$ or $R+\sum_{s\in T_{\mathcal L},\,r_S(\mathcal Ls)<\rho}2^{r_S(\mathcal Ls)}\ge2^\rho/\mathcal B_*(h)$. Is there $\epsilon>0$ such that every admissible $T$ has $|T|\ge m^{1+\epsilon}$ for all large $m$?

## Description

Corrected form of S36593, whose value "the weighted-W-law lower bound" is undefined for maps with a projector or an entangled 3-qubit bra. Here $v(\mathcal L)\le\chi(\mathcal L\psi)$ always. $\mathcal L\psi=\alpha_A\otimes\alpha_B$; the odd-parity projector $\frac12(I-Z^{\otimes(A\setminus X)})$ sends $\alpha_A$ to a nonzero multiple of $W_{A\setminus X}$, so [[S0030]] applies; and $\chi(\alpha\otimes\beta)\ge\chi(\alpha)$. So every decomposition of $\psi$ is admissible (survivors decompose $\mathcal L\psi$; PMK by [[S36630]]), and a yes gives [[S1125]] ([[S36634]]). Admissible configurations need not sum to $\psi$, so this is a relaxation, not a restatement. It is also not the support-level Q-DR (S35783).

Known (referee file `05-referee-04.md`, Section 1.5): admissibility is upward closed (adding members never breaks SV or PMK, since $\mathcal B_*$ is nondecreasing). PMK is automatic on configurations whose images have Schmidt exponent $\le1$ with even multiplicities, and product configurations are of that kind; for them the answer is yes with exponent $1$ ([[S36631]]). Not refuted by: $O(m)$ random states ([[S36590]], fail PMK at the row map, SKETCH); random states plus Bell ladders (S36591/S36632, SKETCH); padding; the look-alike decomposition of $W\otimes W-J\otimes J$ (fails SV, S36592); GHZ configurations ($\Omega(m^2)$). Heuristic (SKETCH): ladders of random states on nested supports give admissible witnesses of size $m^{4/3+o(1)}$ for the row-type maps. So $\epsilon\le\frac13$ may be the limit, and then Q-SK cannot reach [[S0338]].

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Sections 1.4 and 2; `attacks/round55-beyond-linear/05-referee-04.md`, Section 1.5.

## History

- 2026-11-22 created in round 55 by the referee of line 04 (file 05), correcting S36593 (explicit values, $h=0$ case).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
