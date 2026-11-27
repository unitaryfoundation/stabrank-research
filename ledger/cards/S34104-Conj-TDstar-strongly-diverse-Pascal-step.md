---
id: S34104
aliases: [S34104]
kind: conjecture
title: TD* - if every optimal decomposition of D^(m+1)_3 is strongly eps m-diverse (no Pauli with nonzero X-part stabilizes more than eps m terms), then chi(D^(m+1)_3) >= chi(D^m_3) + eps m
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S33561, S33565, S33803, S33804, S33951, S34100, S34101, S34102, S34105, S34106]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, open]
lean:
statement_sha: 6a808f7d87446c2d
---

## Statement

There are $\epsilon>0$ and $m_1$ such that for every $m\ge m_1$ the following holds. Suppose that for every set $T$ of $\chi(D^{m+1}_3)$ stabilizer states with $\delta_{m+1,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$, every Hermitian Pauli operator $Q=\omega X^SZ^z$ with $S\ne\emptyset$ and each $\lambda\in\{\pm1\}$, at most $\epsilon m$ elements $s\in T$ satisfy $Qs=\lambda s$. Then $\chi(D^{m+1}_3)\ge\chi(D^m_3)+\epsilon m$.

## Description

What remains of twist rigidity after [[S34100]]. It implies the quadratic third layer and $\chi(T^{\otimes M})=\Omega(M^2)$ ([[S34102]]). It is implied by [[S33803]] (TD, whose diversity hypothesis covers only $X$-weight $\ge4$ and all decompositions), and by its intermediate forms (TD with "strongly" in the hypothesis; the same restricted to optimal $T$). Equivalent contrapositive: if $\chi(D^{m+1}_3)<\chi(D^m_3)+\epsilon m$, some optimal decomposition has more than $\epsilon m$ terms with a common stabilizer of nonzero $X$-part.

The hypothesis is not a restriction of the class in the regime that matters. By [[S34101]], if $\Delta_5=\chi(D^{m+1}_3)-\chi(D^{m-4}_3)<\epsilon m$, then every decomposition of excess $e$ is strongly $(e+\epsilon m)$-diverse, has fewer than $e+\epsilon m$ terms with $\sum_{i\in S}x_i\equiv1$ on the support for each $|S|\le5$, and restricts under $\langle0_S|$, $|S|\le5$, to decompositions of $D^{m+1-|S|}_3$ of excess $<e+\epsilon m$ (route file, Proposition 5). The proof of [[S34102]] uses only the window form W$_\epsilon$: $\Delta_5(m+1)\ge\epsilon m$ for large $m$.

Barriers. The scaled odd-Hamming system ([[S33951]]) satisfies every linear constraint known here, including the anchored and odd-parity ones ([[S34105]]), so a proof needs junk cancellation. Aligned two-term cancellation is controlled by [[S34106]] (it creates shared stabilizers); the quadratic-phase cancellation used by the tiles of [[S0312]] is not. Tile packings satisfy [[S33803]]'s hypothesis but violate this one for $\epsilon<\frac15$: an anchored $X_aX_b$ stabilizes about $\frac m5$ terms.

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Sections 1.4–1.6 and 2.

## History

- 2026-11-22 created in round 52 by line 46.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
