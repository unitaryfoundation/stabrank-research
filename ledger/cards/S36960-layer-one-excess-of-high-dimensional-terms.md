---
id: S36960
aliases: [S36960]
kind: theorem
title: layer-one excess of high-dimensional terms - a zero-sum free decomposition of W_m whose top term has dimension at least (4s+2Lambda(K)+2)(8s+2)^s has at least ceil(m/2)+s terms; optimal decompositions of W_m have all terms of dimension m^(1/2+o(1))
status: proved
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0004, S0030, S36660, S36781]
assumes: []
concludes: []
related: [S36782, S36780, S33801, S35821, S35822, S36332, S36060, S36750]
proofs: [attacks/round55-beyond-linear/15-referee-10b.md]
referees: []
superseded_by:
tags: [W-state, layer-1, Lagrangian, cluster, excess, uncertainty-principle, NORM-BASED]
lean:
statement_sha: 60a623c461bf3a05
---

## Statement

Let $m\ge2$, let $\Lambda$ be as in S36660, and let $\sum_{u\in T}c_uu=W_m$ with $T$ a set of $K$ stabilizer states on $m$ qubits such that $\sum_{u\in N}c_uu\ne0$ for every nonempty $N\subseteq T$. If some $t\in T$ of maximal support dimension $d_t$ and some integer $s\ge1$ satisfy $d_t\ge(4s+2\Lambda(K)+2)(8s+2)^s$, then $K\ge\lceil m/2\rceil+s$. In particular every element of a decomposition of $W_m$ into $\lceil m/2\rceil$ stabilizer states has support dimension $<10\,(6+2\Lambda(\lceil m/2\rceil))$.

## Description

The layer-1 run of the near-cluster closure S36781, written as the sanity test of the second-layer bound S36782 (referee B of round 55, line 10). Proof: S36781 with $\phi=W_m$ and $B$ all coordinates ($p=d_t$) gives a Hermitian Pauli $Q$ with $X$-part of weight $\ge2$ and $Q=+1$ on $s+1$ elements of $T$; apply $\frac12(I-Q)$ and restrict two coordinates $k,l$ of the $X$-part to $0$: $QW_m$ vanishes there, $W_m$ becomes $W_{m-2}$, the surviving terms become stabilizer states or $0$, so $K\ge s+1+\chi(W_{m-2})=s+\lceil m/2\rceil$ by S0030. The second clause is $s=1$ for an optimal (hence zero-sum free) decomposition; it is line 10's test (T5). Why this does not make $\chi(W_m)$ superlinear: block reach at layer 1 only gives $d_t\ge m/K-1$, so optimal decompositions never offer a term above the threshold; at layer 2 the quadratic incidence count of block reach (S36372) does. The statement prices high-dimensional terms at layer 1 (excess at least about $\log(d_t/\sqrt K)/\log\log$), consistent with the giant webs S36060 (excess about $m\log m$) and with Lagrangian sparsity S36332(a). NORM-BASED through S36660(a) and S2303(2).

## Evidence

`attacks/round55-beyond-linear/15-referee-10b.md`, Section 1.5, test (S3); S36781 from `attacks/round55-beyond-linear/10-no-padding.md`, Section 1.2.

## History

- 2026-11-22 created in round 55 by referee B of line 10 (file 15).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
