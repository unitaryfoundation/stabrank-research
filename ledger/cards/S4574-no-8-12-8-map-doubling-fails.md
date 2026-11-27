---
id: S4574
aliases: [S4574]
kind: theorem
title: Every (6,11,8) map is nine rank-2 forms on a spread of the elliptic quadric plus a doubled bent, and no (8,m,8) map has m <= 12, so constant-weight maps cannot improve E(8) <= 14
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S0039, S4570]
assumes: []
concludes: []
related: [S4532, S4572]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U09.md]
superseded_by:
tags: [round40, gadget, constant-weight, nonexistence, barrier, delta-0]
lean:
statement_sha: 5567fb900e669e44
---

## Statement

With the notation of S4570:

1. A $(6,11,8)$ map consists of nine functions $1+\mathbf 1_{W_i}$, $W_i$ of codimension 2, and two equal bent functions $b$ of weight 36. The lines $W_i^\perp$ are pairwise disjoint, with union the 27 nonzero $u$ at which the Walsh transform of $(-1)^b$ is $-8$. Such maps exist: on $\mathbb F_4^3$ take $b=\sum_iN(x_i)$ and $N(\ell(x))$ for $\ell$ the nine points $e_i+te_j$, $i<j$, $t\in\mathbb F_4^*$.
2. There is no $(8,m,8)$ map with $m\le12$. Consequently, any decomposition of $\delta_0$ on $\mathbb F_2^8$ coming from a constant-weight map has at least 14 terms counted with multiplicity.

## Description

Since $E(8)\le14$ is the tensor bound and $E(8)\le13$ is what would improve the exponent, constant-weight maps cannot help at $h=8$. In particular the doubling $(4,3,2)\to(6,6,4)\to(8,12,8)$ stops: the gadget is the end of its chain. Proof of 2. If $f_1$ is $1+\mathbf 1_{W_1}$, the other eleven restrict to a $(6,11,8)$ map on $W_1$, and all bent functions must be in the doubled pair, since a bent function keeps polar rank at least 4 on $W_1$. The number of bent functions is odd by the Walsh identity mod 32, so it is 1. Mod 64, the dual bent is a sum of indicators of the supports of half-rank 3 functions, so there are at least four of them, and weights then force 7 functions of type $1+\mathbf 1_W$ and exactly 4 of half-rank 3. Each of the 21 points of $\bigcup W_i^\perp\setminus0$ must lie in 3 of 4 supports, and only 13 points do.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Lemma 5.1, Theorem 5.2.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U09.md`): Minor. Clause 1 and the nonexistence for $m\le12$ verified. The term count holds with multiplicity, since repeated coordinates give fewer phases; repaired before sealing.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
