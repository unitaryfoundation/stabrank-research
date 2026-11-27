---
id: S1641
aliases: [S1641]
kind: theorem
title: flat-layer stability - a d-flat with eps binom(d,k) layer points is invariant under a Young group with fewer than 6k^2/eps big blocks carrying a quarter of its layer mass
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S1640, S4171]
related: [S1642, S1643, S0316]
proofs: [attacks/round30-structure/02-flat-layer-stability.md]
referees: [attacks/round30-structure/09-referee-02.md, attacks/round36-referee/referee-N53.md]
superseded_by:
tags: [Dicke, geometry, coding, stability, symmetry]
statement_sha: 7c4d8d9b33d78881
---

## Statement

Let $A\subseteq\mathbb F_2^n$ be a $d$-flat with $d\ge2k$ and $|A\cap\Lambda_k|\ge\epsilon\binom dk$, where $\epsilon\ge\frac{2k}{d-2k+1}$. Let $B$ be any information set of $A$ and $\delta=\epsilon/(6k^2)$. Let $P_1,\dots,P_q$ be the swap classes of $A$ ([[S1640]]) with $|P_j\cap B|>\delta d$, and $W=\bigcup_j(P_j\cap B)$. Then $q<6k^2/\epsilon$; $A$ is invariant under $\prod_jS_{P_j}$; $A\cap\{x:x_i=0\ \forall i\notin W\}$ is the preimage of an affine subspace of $\mathbb F_2^q$ under $x\mapsto(\sum_{i\in P_j\cap B}x_i)_j$, so it has codimension $\le q$ in the $|W|$-cube; and it contains at least $\frac\epsilon4\binom dk$ points of $\Lambda_k$, so $\binom{|W|}k\ge\frac\epsilon4\binom dk$. In particular $\sigma(A)\ge\epsilon d/(k^2+4)$.

## Description

The stability form of polynomial rigidity [[S0065]]: a flat that carries a fixed fraction of its maximal layer count is, on a coordinate set of linear size, a block-parity flat on boundedly many large blocks ("close to a coordinate subcube, up to few weight constraints"), and has a large Young symmetry. Proof: the information-set split puts all but $D_{k-1}(d)\le\frac k{d-2k+1}\binom dk$ layer points into the coordinate $d$-cube on $B$; [[S1640]](a) at $\delta=\epsilon/(6k^2)$ loses at most $\frac\epsilon4\binom dk$ more outside $W$. The bound on $\sigma$ is [[S1640]](b) solved for $\sigma$. Sharp in all three parameters ([[S1642]]): the threshold $\epsilon\approx1/d$ (Hamming cosets have density $\approx1/d$ and $\sigma=1$), the number $\Theta(1/\epsilon)$ of big blocks, and the need for $\Omega(\epsilon^{-2/k})$ weight constraints rather than $O(\log(1/\epsilon))$. It gives invariance of the support only, not of the phase of a piece on $A$.

## Evidence

Route file Theorem 1.2; checks as in [[S1640]].

## History

- 2026-10-10 created in round 30 by route 02.
- 2026-10-10 refereed Correct by round 30 route 09 (`attacks/round30-structure/09-referee-02.md`): every step re-derived ($\delta\le1$, $\frac\epsilon2-\frac\epsilon4$, codimension, $\sigma\ge\epsilon d/(k^2-k+4)$, slightly better than stated). Status set to refereed.
- 2026-10-30 Lemma 2.1, every $k$, is S4171(1); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N53.md`): Correct. Every clause follows from the split plus S1640(a); $\delta\le1$ and $\sigma(A)\ge\epsilon d/(k^2+4)$, unwritten in the route, each check in two lines. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
