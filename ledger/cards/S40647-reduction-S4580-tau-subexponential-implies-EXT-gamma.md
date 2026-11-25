---
id: S40647
aliases: [S40647]
kind: theorem
title: reduction - positive answer to S4580 (tau(V) <= 2^(O(s^c)), c < 1/2) implies EXT_c (S39565)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2306, S4547]
assumes: [S4580]
concludes: [S39565]
related: [S0023, S2305, S39566, S40650]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [reduction, conditioning, extent, superspace, NORM-BASED, round62]
lean:
statement_sha: 67a771dc671c0dae
---

## Statement

If there exist $c<\frac12$ and $C>0$ such that $\tau(V)\le2^{Cs^c}$ for every span $V$ of $s\ge1$ full-support phases (positive answer to [[S4580]]), then $c>0$ and $\log_2\mathcal S_{\mathrm{opt}}(k)\le(2^cC)k^c$ for all $k\ge1$; in particular [[S39565]] (EXT$_\gamma$) holds with $\gamma=c$.

## Description

NORM-BASED. Wires the high-priority conditioning question [[S4580]] into the reduction DAG to [[S39565]] (and thence in 2 hops to the goal [[S0023]], both exact and approximate, via [[S39566]] and [[S2305]]).

Proof: $\tau(V)\ge\dim V$ forces $c>0$. Given $|v\rangle\ne0$ with $\chi(|v\rangle)\le k$, [[S2306]](1) gives $F\in\mathrm{Cliff}_n$ with $F|v\rangle$ in a span $V$ of $r\le2k-1$ full-support phases. By Clifford invariance of $\xi$ and [[S4547]](1), $\xi(|v\rangle)=\xi(F|v\rangle)\le\tau(V)\||v\rangle\|^2\le2^{Cr^c}\||v\rangle\|^2\le2^{(2^cC)k^c}\||v\rangle\|^2$.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.7 (Theorem 8).

## History

- 2026-11-25 created in round 62 by line 07.
