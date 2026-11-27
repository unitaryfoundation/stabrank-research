---
id: S33980
aliases: [S33980]
kind: theorem
title: clause (i) of S33832 (bounded W-gadget energy) is equivalent, with the same constant, to the l2 bound for optimal decompositions of W_m at even m; it implies the no-amplifier clause (ii) for even a
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33001, S33830]
assumes: []
concludes: []
related: [S33832, S33831, S33537, S33531, S33681]
proofs: [attacks/round52-first-rungs/45-referee-40.md]
referees: []
superseded_by:
tags: [W-state, stability, gadget, NORM-BASED, referee-fix]
lean:
statement_sha: afde7160eec9a953
---

## Statement

For $C>0$ the following are equivalent. (a) Every $(a,b,D)$-gadget of [[S33001]] satisfies $e_G\le C(a-b)$, with $e_G$ as in [[S33830]]. (b) For every even $m$ and every set $T$ of $\frac m2$ stabilizer states on $m$ qubits with $W_m\in\operatorname{span}T$, the unique representation $W_m/\|W_m\|=\sum_{t\in T}\hat c_t\,t/\|t\|$ has $\sum_t|\hat c_t|^2\le C$. Moreover, if (a) holds, then every weighted $(a,b)$-gadget of [[S33830]] with $a$ even and $b\ge1$ has $b\rho^2<a$.

## Description

NORM-BASED. A referee fix for [[S33832]]. That card calls its clause (i) the gadget-side shadow of the excess-$0$ case of [[S33537]], but clause (i) is that case itself at even $m$.

(a) implies (b). [[S33001]] allows $b=0$ and $D=0$, and an $(m,0,0)$-gadget is exactly an optimal decomposition $T$ of $W_m$ with $m$ even. Its energy is $e_T=\sum_t|c_t|^2|A_t|=m\sum_t|\hat c_t|^2$.

(b) implies (a). For even $a$, the families $S_H$ of [[S33830]] decompose $W_{a^H}$ optimally and their $\ell^2$ mass tends to $e_G/(a-b)$. For odd $a$, use the variant of [[S33001]] for $W_{a^H+1}$. The last remainder plus $\delta_{e_{m+1}}$ is paired by $\frac{b^H+1}2$ unit-weight pairs, so the mass is $\bigl(e_G\frac{a^H-b^H}{a-b}+b^H+1\bigr)/(a^H+1)\to e_G/(a-b)$. Both families are optimal ([[S0030]]), so their representations are unique.

The last sentence follows because an even-$a$ amplifier gives even $m=a^H$ with mass tending to $\infty$ ([[S33830]](b)).

Restricting (a) to $b\ge1$ changes nothing. Pad $T$ with a disjoint copy of the $5$-gadget. This gives an $(m+5,1)$-gadget with $e_G/(a-b)=\frac{m\|\hat c\|^2+8}{m+4}$.

Consequence: the content of [[S33832]] beyond the excess-$0$ $\ell^2$ bound at even $m$ is the no-amplifier clause at odd $a$, for example $(7,1)$ and $(9,3)$. There the odd-$m$ variant cannot be used, because it would pair a point of weight $\rho^H$ with the weight-$1$ point $e_{m+1}$.

## Evidence

`attacks/round52-first-rungs/45-referee-40.md`, Section 1.1 (referee of line 40).

## History

- 2026-11-22 created in round 52 (wave 4) by referee line 45 (check of line 40). Proposed: record in the History of S33832 that its clause (i) is equivalent to (b) here, and that its Description's "gadget-side shadow" should read "equivalent at even m (S33980)".
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
