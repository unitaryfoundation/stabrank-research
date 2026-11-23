---
id: S35658
aliases: [S35658]
kind: theorem
title: reduction - UDcov (S35657) with exponent gamma gives chi(D^n_3) >= c n^(3/(1+3 gamma)), hence S33281 for gamma < 2/3
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: [S35750]
concludes: [S33281]
related: [S35507, S34733, S35656]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: []
superseded_by: S35615
tags: [Dicke, third-layer, dimension, covering, reduction]
lean:
statement_sha: 5482d8a65db3b37f
---

## Statement

If [[S35657]] holds with constants $\gamma,C$, then $\chi(D^n_3)^{1+3\gamma}\ge c_C\,n^3$ for all large $n$; for $\gamma<\frac23$ this is [[S33281]] with $\epsilon=\frac{2-3\gamma}{1+3\gamma}$.

## Description

A flat of dimension $d$ has an information set of $d$ coordinates, onto which it projects bijectively; weight-3 points go to points of weight $\le3$, so it contains at most $\binom d{\le3}\le(d+1)^3$ weight-3 points. Every triple lies in a term of dimension $\le C\chi^\gamma$, so $\binom n3\le C\chi\,(C\chi^\gamma+1)^3$. At $\gamma=\frac12$ (the uncertainty scale of [[S2303]]) the bound is $n^{6/5}$ up to logarithms. The exponent window: superlinear iff $\gamma<\frac23$; superquadratic, hence implying [[S1125]] by [[S35511]], iff $\gamma<\frac16$. So UDcov is in the window not blocked at layer 2 exactly for $\frac16\le\gamma<\frac23$, which contains the uncertainty scale $\frac12$.

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.3 (Theorem 1.5).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35615 (referee).
