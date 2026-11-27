---
id: S38335
aliases: [S38335]
kind: conjecture
title: Conj BK (bra kill) - in the capped window some optimal decomposition of W_m^(j+1) has a block C and a stabilizer bra sigma on C, not orthogonal to W_m, that kills a constant fraction of its terms
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38331]
assumes: []
concludes: []
related: [S38332, S38334, S38336, S38190, S38016, S37384, S35821]
proofs: []
referees: []
superseded_by:
tags: [W-tower, kill, entanglement, Lagrangian, conjecture]
lean:
statement_sha: ee002e8ba0c14d99
---

## Statement

There are $\delta'\in(0,1)$, $\epsilon\in(0,1]$ and $m_0$ such that, with $\delta=\frac{\delta'}{1-\delta'}$, for all $m\ge m_0$ and all integers $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, there exist an optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ (a set of $\chi(W_m^{\otimes(j+1)})$ stabilizer states whose span contains it), one of the $j+1$ factor blocks $C$, and a stabilizer state $\sigma$ on $C$ with $\langle\sigma|W_m\rangle\ne0$ and $|\{t\in T:\langle\sigma|_Ct=0\}|\ge\delta'|T|$.

## Description

The smallest open statement left by line 03 of round 58. It implies TG$'$ (S38190) and hence [[S0023]] ([[S38336]]). By [[S38331]](i) a bra kills $t$ iff its signs disagree with those of $t$ somewhere on $S_\sigma\cap L_t$ ($L_t$ the $C$-local group of $t$), so BK asks for one Lagrangian, adapted to $T$, that meets the local groups of a constant fraction of the terms with disagreeing signs. Sufficient conditions: (LE) low-entanglement mass $\frac1{12}\sum_t2^{-r_t(C)}\ge(\delta'+\frac{40}m)|T|$ (then a uniform bra works, [[S38332]]); (CP) a common local Pauli $\epsilon g$ on $C$ with $\epsilon gW_m\ne W_m$ in the signed local groups of $\delta'|T|$ terms (the cluster/R5 form of [[S37384]], [[S35821]] and the twist coherence of [[S38016]]). Equivalent averaged form: some distribution of bras chosen after $T$ has $\mathbb E[\mathbf 1(\langle\sigma|W_m\rangle\ne0)\cdot\#\text{kills}]\ge\delta'|T|$. By [[S38332]](b) a counterexample must have, for every block, almost all terms entangled with that block at level $\to\infty$; by [[S38334]] decomposition-independent bras cannot prove BK for such terms. It fails for $\chi(T^{\otimes2})=\chi(T)$ (maximally entangled terms), consistent with the requirement that $m$ be large. Not known to follow from TG$'$.

## Evidence

`attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md` §2 (statement and restatement checks 1-5).

## History

- 2026-11-23 created in round 58 by line 03.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
