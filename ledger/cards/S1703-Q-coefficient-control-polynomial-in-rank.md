---
id: S1703
aliases: [S1703]
kind: question
title: "coefficient control - does every 0/1 vector have a decomposition with measure-weighted mass L_mu <= C chi^gamma"
status: stated
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001]
assumes: []
concludes: []
related: [S1700, S1702, S1704, S1483, S1425, S0340, S0180, S2301, S2304, S2305]
proofs: []
referees: [attacks/round30-structure/11-referee-05.md]
superseded_by: 
tags: [question, coefficients, extent, round30]
lean:
statement_sha: 950c750154bbe8b1
---

## Statement

For $f:\mathbb F_2^n\to\{0,1\}$ let $L_\mu(f)$ be the infimum of $\sum_i|c_i|2^{-\mathrm{codim}A_i/2}$ over all decompositions $f=\sum_ic_is_i$ ($c_i\in\mathbb C$, $s_i$ unnormalised stabilizer states supported on flats $A_i$, any number of terms), and $\chi(f)$ the stabilizer rank over $\mathbb C$. Are there $\gamma>0$ and $C$ with $L_\mu(f)\le C\chi(f)^\gamma$ for every $n$ and every $f$?

## Description

$L_\mu(f)=\sqrt{\delta(f)\xi(\hat f)}$ (density times stabilizer extent of the normalised vector). With $\gamma<\frac14$ a yes gives [[S1425]] through [[S1700]]; but by [[S1702]] a yes with any $\gamma>0$ already gives $\chi(t_{3,0})\ge(c\,1.035^n)^{1/\gamma}$ and so an exponential lower bound for $\chi(T^{\otimes m})$ ([[S1704]]). It is the $0/1$-target form of "extent is polynomial in rank", the coefficient-conditioning question behind [[S0340]]'s Gram criterion; it holds trivially on flats and on the rank-$2$ shapes of [[S0180]] ($L\le2$), and with $\gamma=\frac12+o(1)$ on random functions of $m$ qubits ($L_\mu\le2^{m/2}$ as a sum of points, $\chi\ge2^m/O(m^2)$ by counting). No counterexample is known; one would be a $0/1$ family whose every decomposition, of any length, has mass superpolynomial in the rank.

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.3.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 checked by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 5): well posed; Description claims (flats, S0180 shapes, random functions) checked. Question, status stays `stated`.
