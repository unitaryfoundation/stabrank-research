---
id: S35410
aliases: [S35410]
kind: proposition
title: upward transfer, cover form (corrected sharpness) - matching number <= (k+2) chi, cover number <= (k+1)(k+2) chi, |top| <= (k+1)(k+2) chi T_k(chi); the matching vector is within (k+2)/2 for the matching number and (k+1)(k+2)/2 for the cover number
status: proved
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0030, S0031, S35340]
assumes: []
concludes: []
related: [S35357, S35342, S35355, S35358, S35346]
proofs: [attacks/round53-pg/04-layer-ladder.md, attacks/round53-pg/06-referee-04.md]
referees: []
superseded_by:
tags: [Dicke, support-rank, ladder, transfer, projection-separation]
lean:
statement_sha: 4feb7f067f41b9f5
---

## Statement

Let $k\ge0$, let $g\ne0$ be supported in $\{x:|x|\le k+1\}$, put $K=\chi(g)$, and let $H$ be the set of weight-$(k+1)$ points of $\mathrm{supp}\,g$, viewed as a $(k+1)$-uniform hypergraph on the coordinates. Then the matching number satisfies $\nu(H)\le(k+2)K$, the vertex-cover number satisfies $\tau(H)\le(k+1)(k+2)K$, and $|H|\le(k+1)(k+2)K\cdot T_k(K)$, with $T_k$ as in [[S35340]]. For every $m\ge1$ the matching vector $\sum_{b=1}^m|\mathbf 1_{B_b}\rangle$ ($B_1,\dots,B_m$ disjoint $(k+1)$-sets) has $\chi=\lceil m/2\rceil$ and $\nu(H)=\tau(H)=m$. So the first bound is attained up to a factor at most $\frac{k+2}2$ (for even $m$), and the second up to a factor at most $\frac{(k+1)(k+2)}2$.

## Description

Replaces [[S35357]], whose Statement claimed both bounds "sharp up to the factor $k+2$". For the cover number, the only witness given (the matching vector) leaves the factor $\frac{(k+1)(k+2)}2$, which exceeds $k+2$ for $k\ge2$. The bounds and their proof are unchanged.

Proof (from `04-layer-ladder.md`, Proposition 1.10). Run the projection-separation recursion of [[S0031]] at layer $k+1$, as in [[S35342]], with potential the number of edges of a fixed matching that are still top points. Branch 1 (all terms are points) gives $K\ge|\mathcal M|$. In Branch 2 the new vector keeps, with a factor $\frac12$, every top point avoiding a set $J'$ of at most $k+2$ coordinates, and its rank drops by at least one. Each coordinate lies in at most one matching edge, so $\nu\le(k+2)K$. The vertices of a maximal matching cover $H$. The slice $\langle1|_j$ shows that a coordinate lies in at most $T_k(K)$ top points.

The matching vector: CNOTs from the first qubit of each block to its other qubits send $1^{k+1}\mapsto10^k$ and fix $0^{k+1}$. So the vector is CNOT-equivalent to $W_m\otimes|0\rangle$, and $\chi=\lceil m/2\rceil$ ([[S0030]]). The degree factor $T_k(K)$ is attained exactly by $g'\otimes|1\rangle$ for any extremal $g'$ of $T_k(K)$. Whether $\tau(H)\ge c_kK$ with $c_k$ growing in $k$ is possible is not known.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.6 (Proposition 1.10); `attacks/round53-pg/06-referee-04.md`, verdict on S35357.

## History

- 2026-11-22 created in round 53 by referee line 06 (fix card for S35357; the sharpness clause for the cover number was unsupported for $k\ge2$).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
