---
id: S38011
aliases: [S38011]
kind: conjecture
title: Conj LS - layered relative sharing - some alpha > 1/2 such that at every layer k >= 3 some optimal decomposition of W_m^(x)(k-1) (x) W_c has a move of length r with drop at least c_0(k) r chi(W_m^(x)(k-1))^alpha
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941]
assumes: []
concludes: []
related: [S38010, S38012, S38014, S37942, S37946, S37664, S38015, S0622]
proofs: []
referees: []
superseded_by:
tags: [W-state, sharing, move, existence-form, layer-induction, open]
lean:
statement_sha: 4f253e8ec7d560b4
---

## Statement

There is $\alpha\in(\frac12,1]$ such that for every integer $k\ge3$ there are $c_0>0$ and $m_0$ with the following property. For all $m\ge m_0$ and every integer $c$ with $\lceil m/2\rceil+2\le c\le m$ there are a decomposition $T$ of $W_m^{\otimes(k-1)}\otimes W_c$ into $\chi(W_m^{\otimes(k-1)}\otimes W_c)$ stabilizer states, an integer $r$ with $1\le r\le c-\lceil m/2\rceil$, and an admissible move $M$ of length $r$ at $c$ in the sense of [[S37941]] (with $\Phi=W_m^{\otimes(k-1)}$) such that $|T|-\dim\operatorname{span}\{Mt:t\in T\}\ge c_0\,r\,\chi(W_m^{\otimes(k-1)})^{\alpha}$.

## Description

The user's layer induction in its natural relative form: at each layer, some optimal decomposition shares a power $\alpha>\frac12$ of the rank of the layer below in one move. By [[S38010]](a) it gives exponents $\beta_k\to\frac1{1-\alpha}>2$, and it implies ESM at some layer ([[S38014]]), hence [[S0622]] ([[S38013]]). The threshold $\frac12$ is sharp for the ladder: at $\alpha=\frac12$ the exponents are $2-2^{-j}$, and line 01's consistency model ([[S37664]](a)) is exactly $\alpha=\frac12$.

Restatement check. (1) Without optimality of $T$ it is the increment law $\chi(\Phi_{k-1}\otimes W_c)-\chi(\Phi_{k-1}\otimes W_{c-r})\ge c_0r\chi(\Phi_{k-1})^\alpha$ in disguise (split decompositions), as for [[S37942]]. (2) Drops are at most $\lceil r/2\rceil\chi(\Phi_{k-1})$, so $\alpha\le1$ is the right range; at $\alpha=1$ it is the existence form of MW(1) on the $W$ tower. (3) Holds wherever product decompositions are optimal (drop $\lceil m/2\rceil^{k-1}$, $\alpha=1$). (4) Universal versions (every optimal $T$) at $k=3$ with $\alpha>\frac12$ contradict optimality of products at powers of two ([[S37946]], spread drops $m/2$); at layer $k\ge4$ the spread decompositions allow $\alpha\le\frac{k-2}{k-1}$ ([[S38015]]). (5) The same law at layer 2 (gain $\chi(W_m)^\alpha$) would be a second layer of exponent $1+\alpha>\frac32$; it is excluded from the statement, which starts at $k=3$ and needs no second-layer input. (6) Not smaller than ESM: at its decisive layer it is an absolute law $m^{1+\epsilon}$; below that layer it asks drops below the block size $m$. Novelty against the full INDEX not checked (no Grep).

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.2.

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
