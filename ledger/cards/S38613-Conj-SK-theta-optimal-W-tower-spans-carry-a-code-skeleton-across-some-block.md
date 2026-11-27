---
id: S38613
aliases: [S38613]
kind: conjecture
title: Conj SK_theta (skeleton) - on the PG range some optimal span of W_m^(j+1) contains, across some block, independent vectors whose C-marginal spaces a uniform stabilizer bra annihilates with total probability at least (c m^-theta + 40/m) dim V; block-bra form of BK*_theta
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38607, S38609, S38610, S38614, S38608, S38332]
proofs: []
referees: []
superseded_by:
tags: [W-tower, skeleton, conjecture, random-bra, rigidity]
lean:
statement_sha: 689d51def8483b3a
---

## Statement

There are $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$, $c\in(0,1)$ and $m_0$ such that for all integers $m\ge m_0$ and $1\le j\le\lceil m^\theta\rceil\log_2^2m$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, there exist a linear space $V$ spanned by stabilizer states with $W_m^{\otimes(j+1)}\in V$ and $\dim V=\chi(W_m^{\otimes(j+1)})$, one of the $j+1$ blocks $C$ of $m$ qubits, and linearly independent $v_1,\dots,v_k\in V$ such that
$$\sum_{l=1}^k\Pr_\sigma\big[(\langle\sigma|_C\otimes I)v_l=0\big]\ \ge\ \Big(c\,m^{-\theta}+\frac{40}m\Big)\dim V,$$
where $\sigma$ is a uniformly random stabilizer state on $C$.

## Description

The sharp rigidity statement of round 59 line 01 (`attacks/round59-bk-star/01-linear-merge-law.md` §1.6, §2). $(\langle\sigma|_C\otimes I)v=0$ iff $\sigma$ is orthogonal to the $C$-marginal space $X_v$ of $v$. A stall forces the opposite inequality, $\sum_l\Pr[\sigma\perp X_{v_l}]\le\Delta+\frac{40}m\chi(W_m^{\otimes j})$, for every block (S38609(c)); SK$_\theta$ implies BK$^*_\theta$ (S38614), hence S0023.

Examples of skeleton mass (S38607): a term or vector whose $X_v$ is a stabilizer code of dimension $2^s$ counts $p(s)\ge\frac1{12}2^{-s}$ ($\frac13(1-2^{-m})$ for $s=0$); product vectors $u\otimes w$ with $u$ a stabilizer state count $\frac13(1-2^{-m})$; closed Pauli-partner classes count $\frac13(1-2^{-m})$ per term.

Restatement checks. (1) Not PG$_\theta$ or TG$'$ in disguise: it asks for explicit vectors in an optimal span with stabilizer-friendly marginals on one block; growth through waste, through maps acting on the other blocks, or through bras chosen after $V$ (higher-order dependences) would not give it. (2) Stronger than BK$^*_\theta$ (S38614); the converse is not known (generic merges with $\dim\sum_tY_t<\dim V$ need no skeleton). (3) False for the $T$-analogue, as it must be: the optimal spans of $T^{\otimes2}$, $T^{\otimes6}$ across a single qubit contain no vector with a code marginal of dimension $1$, and higher marginals of one qubit are the whole space (S38608). (4) True for product spans $V_W\otimes V_\Psi$ (pair-state factors are stabilizer states), which are not known to be optimal. (5) Kill-only special case: the terms of an optimal basis as the $v_l$; this is RB's low-entanglement regime (BK's check (LE), S38335). A counterexample is an optimal span that is a near-*magic-skeleton* span across every block, like $\mathrm{span}\{T\otimes T,ZT\otimes ZT\}$. (6) The uncapped version uniform in $\Psi$ is too strong (as for S38610). (7) Not vacuous ($j=1$ in range); open even at $j=1$.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.3-§1.6, §2.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
