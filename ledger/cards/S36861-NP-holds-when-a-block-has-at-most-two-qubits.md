---
id: S36861
aliases: [S36861]
kind: proposition
title: NP at small shapes - if a or b is at most 2, a padded top term of any optimal decomposition of W_a x W_b by r terms has dimension at most 1 + 12 sqrt(4r log2(8r)) (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0316, S0318, S33801, S36091, S2303]
assumes: []
concludes: []
related: [S36476, S36822, S36474, S36860]
proofs: [attacks/round55-beyond-linear/12-padding-adversary.md]
referees: [attacks/round55-beyond-linear/16-referee-12.md]
superseded_by:
tags: [W-state, product, padding, small-cases, NORM-BASED, second-layer]
lean:
statement_sha: d173ef0f2a8ea837
---

## Statement

Let $\min(a,b)\le2$, $T$ any optimal decomposition of $W_a\otimes W_b$, $t\in T$ of maximal dimension, and $P\subseteq T\setminus\{t\}$ with $|P|\le r$ and $c_tt+\sum_{u\in P}c_uu\equiv0$ on $A_t$. Then $\dim A_t\le1+12\sqrt{4r\log_2(8r)}$. In particular S36476 and S36822 hold at these shapes, with threshold $p_0(r_0)=2+12\sqrt{4r_0\log_2(8r_0)}=r_0^{1/2+o(1)}$ and without profile-minimality.

## Description

For $a=2$ the slices $\langle01|_{B_1}$ and $\langle10|_{B_1}$ of an optimal decomposition are optimal decompositions of $W_b$ ([[S0318]]: $\gamma(2,b)=\lceil b/2\rceil$; [[S0316]]: supports in $\{01,10\}\times\mathrm{Odd}_b$), every slice has dimension one less than its term, and the padding passes to the slice. At layer 1, [[S33801]] with [[S36091]] ($k=1$) gives relative invariance $\le1$, hence radical $\le2$, for every partner; the Walsh transform turns the padding into a combination of $\le4r$ full-support phases equal to a multiple of $\delta_0$, and [[S2303]](2) bounds the dimension (re-derivation of fix F3 of `06-referee-01.md`). $a=1$ is layer 1 directly. NORM-BASED through [[S2303]](2). Says nothing about the regime $a,b\to\infty$ of the descent [[S36661]].

## Evidence

`attacks/round55-beyond-linear/12-padding-adversary.md`, Section 1.2 (Proposition 2).

## History

- 2026-11-22 created in round 55 by line 12.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/16-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
