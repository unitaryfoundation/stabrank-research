---
id: S38762
aliases: [S38762]
kind: conjecture
title: Conj SML_exists - below the cap, whenever f(c) = chi(W_m^j x W_c) <= 2 chi(W_m^j) with m/2+1 <= c <= m, some optimal decomposition of W_m^j x W_c loses at least c0 r chi(W_m^j)/m dimensions under an admissible map contracting r block qubits onto W_m^j x W_(c-r); weaker than SML (S38725), implies PBIL (S38761)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38761, S38763, S38725, S38726, S37703, S38720, S38760]
proofs: []
referees: []
superseded_by:
tags: [W-tower, partial-block, move-law, conjecture]
lean:
statement_sha: 27c8c3a735c2a0cb
---

## Statement

There are $c_0>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, writing $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$ and $f(c)=\chi(\Psi\otimes W_c)$: for every integer $c$ with $\frac m2+1\le c\le m$ and $f(c)\le2g$ there exist an optimal decomposition $B$ of $\Psi\otimes W_c$ (a set of $f(c)$ stabilizer states whose span contains $\Psi\otimes W_c$), an integer $r$ with $1\le r\le c-1$, and a linear map $M$ that sends stabilizer states to stabilizer states or $0$, with $M(\Psi\otimes W_c)=\kappa\,\Psi\otimes W_{c-r}$ for some $\kappa\ne0$, such that $|B|-\dim\mathrm{span}\{Mb:b\in B\}\ge c_0\,r\,g/m$.

## Description

The move form of PBIL on some optimal decomposition. It is the TG$'$-scale analogue of round 57's SM ([[S37703]]): the gain rate is $c_0g/m$ per coordinate instead of $m^{1+\epsilon}$, dimension drop replaces kills, and all $j$ replace $j=2$. It is weaker than SML (S38725), which asks the drop for every linearly independent spanning set of size at most $2g$. SML is needed only for a one-decomposition witness.

A proof may use optimality at each stage: exchange, minimality, and the stall consequences available when $f(c)\le2g$. SML forbids these. Example of $M$: R5 moves $\langle00|_{ab}\frac12(I-Q)$ with $Q$ a Pauli whose $X$-part has ones at block qubits $a,b$ (S35821), composed $r/2$ times (S38760).

Restatement checks.
1. Not PBIL or TG$'$ in disguise: it asks for a witnessing map on an optimal decomposition at each partial block.
2. Implied by SML (an optimal $B$ is linearly independent of size $f(c)\le2g$) and implies PBIL (S38763).
3. At steps where $f(\lceil m/2\rceil+1)>2g$ it is vacuous.

## Evidence

`attacks/round59-bk-star/05-referee-04.md` §1.6.

## History

- 2026-11-23 carded by the round-59 coordinator from the proposal of referee 05.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
