---
id: S37785
aliases: [S37785]
kind: conjecture
title: ESh - existence-form sharing at layer 3 - for m/2 <= c <= m some optimal decomposition of W_m (x) W_m (x) W_c has a third-block Pauli projector of drop at least m^(1+eps)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337]
assumes: []
concludes: []
related: [S0622, S37786, S37783, S37784, S37782, S33306, S36240]
proofs: []
referees: []
superseded_by:
tags: [W-state, third-layer, sharing, open, existence-form]
lean:
statement_sha: 8e13e80602992654
---

## Statement

There is $\epsilon>0$ such that for all large $m$ and every integer $c$ with $m/2\le c\le m$, some optimal decomposition $T$ of $W_m\otimes W_m\otimes W_c$ (blocks $B_1,B_2,C$) has a Hermitian Pauli $Q$ whose $X$-part has at least two ones in $C$ and a sign $\epsilon'=\pm1$ with $|T|-\dim\operatorname{span}\{\frac12(I+\epsilon'Q)t:t\in T\}\ge m^{1+\epsilon}$.

## Description

The only form of "forced sharing of factors" (round-57 brief) that survives [[S37783]]/[[S37784]]: universal forms are false on spread decompositions (size-free) or contradict the exact product laws (on optimal ones), and size-conditioned forms are restatements of [[S0622]]. ESh implies [[S0622]] at $k=3$ ([[S37786]]).

Restatement check: no size hypothesis on $T$; not vacuous under a lower bound (a large rank does not produce a projector of large drop in any optimal decomposition); strictly stronger than the increment form $\chi(\psi_c)-\chi(\psi_{c-2})\ge m^{1+\epsilon}$. Consistent with what is known: if the product decomposition is optimal, the aligned product has drop $\ge m^2/4$. A proof cannot go through closure-certified clusters (they have at most $\pi\le m$ elements, [[S37782]](b)); it must choose the decomposition, e.g. by an exchange that aligns factors. The analogous statement for $W_c\otimes D^b_2$ with drop $\ge c'\chi(D^b_2)$ (resp. $c^{\theta-1}\chi(D^b_2)$) gives MW(1) [[S33306]] (resp. MW$(\theta)$).

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 2.

## History

- 2026-11-23 created in round 57 by line 04 (third-layer adversary).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
