---
id: S35659
aliases: [S35659]
kind: theorem
title: reduction - UDmin (S35656) implies UDcov (S35657), multiple covering of every triple, and near-quadratic size for Lambda_3-avoiding decompositions of 1_E
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34132, S35655]
assumes: [S35656]
concludes: [S35750]
related: [S35651, S35658, S34880]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: [attacks/round53-pg/16-referee-13.md]
superseded_by:
tags: [Dicke, third-layer, dimension, junk, reduction]
lean:
statement_sha: 4dd5620e641a0532
---

## Statement

Assume [[S35656]] with constants $\gamma,C$, and let $n$ be large. Then:
(a) [[S35657]] holds with the same $\gamma$ (and constant $\max(C,1)$);
(b) every decomposition $T$ of $\delta_{n,3}$ with $K$ terms and $D'=\lfloor C(2K)^\gamma\rfloor+1\le n-1$ has every weight-3 point in the supports of more than $K/D'$ terms;
(c) every decomposition of $\mathbf 1_{E_n}$ ($E_n=\{|x|\equiv3\ (4),\ |x|\ge7\}$) with $K$ terms and $C(K+2)^\gamma<n-1$ has, through every weight-3 point, a term of support dimension $\le C(K+2)^\gamma$; so decompositions of $\mathbf 1_{E_n}$ whose supports avoid all weight-3 points have $K\ge((n-1)/C)^{1/\gamma}-2$.

## Description

(a) Apply UDmin to an optimal decomposition. (b) If some triple had at most $K/D'$ covering terms, lift each to dimension $D'$ inside $\mathrm{Odd}$ by the staircase [[S35655]] (cost $\le K$); the pieces avoid the triple, so every covering term of the new decomposition (size $\le2K$) has dimension $\ge D'$. (c) Add the sieve pair $\frac12\mathbf 1_{\mathrm{Odd}}+\frac i2S^{\otimes n}\mathbf 1_{\mathrm{Odd}}$ ([[S34132]]), whose terms have dimension $n-1$.

Known $\Lambda_3$-avoiding decompositions of $\mathbf 1_{E_n}$ are quartic (the "first four ones" subcubes with a sieve pair each, $\le2\binom n4$), so (c) is not contradicted; it shows UDmin contains a near-quadratic lower bound for a restricted class.

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.3 (Proposition 1.6).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/16-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
