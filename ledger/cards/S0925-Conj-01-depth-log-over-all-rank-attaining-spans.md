---
id: S0925
aliases: [S0925]
kind: conjecture
title: "Conj - every rank-attaining span of a 0/1 target of rank M has e_min(V,t) <= C log2 M"
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100]
assumes: []
concludes: []
related: [S0585, S0627, S0628, S0426, S0589, S0921, S0922, S0670, S0380, S0381, S0588, S0726, S1000, S2124, S2126, S2127, S2128, S2129, S2200, S2201, S2202, S2203, S2204, S2205, S2206, S2500, S2501, S2502, S2503, S2506, S2507, S2509, S2510]
proofs: []
referees: [attacks/round29-depth/20-referee-16.md]
superseded_by: 
tags: [conjecture, 0/1-target, exchange, rank-attaining, round29]
lean:
statement_sha: e77aead7504fb54a
---

## Statement

There is a constant $C$ such that for every $n$, every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ of dimension $M\ge2$ and every $t\in V\cap\{0,1\}^{2^n}$ with $\chi(t)=M$, one has $e^{\min}(V,t)\le C\log_2M$.

## Description

The strongest form of the $0/1$ exchange law consistent with all data: it bounds the depth of *every* rank-attaining span, not only the best one, so it implies $A_{01}(M)\le C\log_2M$ ([[S0585]]), hence [[S0627]], hence the goal through [[S0628]] (reduction card [[S1000]]). It is false for integral targets ([[S0381]] applied to the two-strand spans of [[S0663]]: integral $t$ with $\chi(t)=M$, unique rank-attaining span, depth $(M+2)/2$), so any proof must use the $0/1$ values. Evidence: all rank-attaining spans of all $0/1$ targets on $\le4$ qubits have $e^{\min}(V,t)\le2$ ([[S0589]]); the sieve square $t_2\otimes t_2$ has a rank-attaining span of depth $4=2\log_2M$ ([[S0588]] Statement), so $C\ge2$ is needed; every known Dicke witness span for $n\le10$ has $e^{\min}(V,t)\in\{0,2\}$ ([[S0726]]); and the main known spans with depth linear in $M$ (two-strand and fan chains, and half-flip chains satisfying condition (iii) of [[S0920]]) are never rank-attaining for $0/1$ vectors ([[S0921]], [[S0922]]; chains failing (iii), such as the first chain of [[S0642]], are not covered), by a rank count: the dimensions that create depth pair $\mathbf 1_T$ with $u'_T$ on a block, and a $0/1$ vector uses one of the two. Against: no evidence beyond $M=4$ for general spans; spans that are not sign chains are untested. A counterexample must be a linear- or polynomial-depth span outside the chain classes of S0921 and S0922 (round 29 route 16 Question 4.2 names the first test case).

## Evidence

- `attacks/round29-depth/16-zero-one-chains.md` Conjecture 4.1.

## History

- 2026-10-10 created in round 29 by route 16.
- 2026-10-10 refereed by round 29 route 20 (`attacks/round29-depth/20-referee-16.md` Section 7): well-posed, stays `stated`; the implication to [[S0627]] and the goal is the two-line reduction [[S1000]]; Description corrected (S0588 is open, only a depth-$4$ rank-attaining span is known; route 06 data concern the known witness spans; integral counterexample via S0381), `uses` completed with S0001.
- 2026-10-14 round 30 route 23 (`attacks/round30-structure/23-cell-01-rank.md`, [[S2127]], [[S2129]]): proved unconditionally with $C=2$ ($e^{\min}(V,t)\le 2\log_2 M$) on the entire class of same-mode sign chains satisfying [[S0920]](i),(iii) with arbitrary level quadratics, arbitrary branching profiles, and arbitrary leaf quadratics (removing hypothesis [[S0920]](ii) from [[S1221]] and settling [[S1063]] and [[S1222]] negatively). Also proved Universal Bridge-Forest Gluing and the Forced Cell-Constancy Dichotomy ([[S2126]]).
- 2026-10-14 progress in round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Sections 2-3, S2200-S2206): resolved unconditionally for all coordinate-free bridge forests (S2203: e^{min}(V,t) <= 2(h(T)+1) <= 2 log_2 M_T) and all loopy bridge pseudoforests via two-way cell cycle holonomy (S2204-S2205), and reduced general cell hypergraphs to the local-kernel quotient mod K_loc(V) (S2206).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
