---
id: S35657
aliases: [S35657]
kind: conjecture
title: UDcov - some near-optimal decomposition of D^n_3 covers every triple by a term of support dimension at most C chi^gamma
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35656, S35658, S35506, S35651, S35660, S33281]
proofs: []
referees: []
superseded_by: S35750
tags: [Dicke, third-layer, dimension, normal-form, open]
lean:
statement_sha: a83c1f436f5e6a00
---

## Statement

UDcov$(\gamma,C)$: there is $n_0$ such that for every $n\ge n_0$ there is a finite set $T$ of stabilizer states with $\delta_{n,3}\in\mathrm{span}\,T$, $|T|\le C\chi(D^n_3)$, such that every point $y$ of weight $3$ lies in the support of some $t\in T$ with $\dim\mathrm{supp}\,t\le C\chi(D^n_3)^\gamma$.

## Description

The weakest dimension hypothesis found by line 13 that gives the superlinear third layer: by [[S35658]] it gives $\chi(D^n_3)\ge cn^{3/(1+3\gamma)}$, superlinear for $\gamma<\frac23$, $n^{6/5-o(1)}$ at the uncertainty scale $\gamma=\frac12$. It bounds only one covering term per triple and feeds the covering count; compare RD$_3$ [[S35506]], which bounds all terms in mean square and feeds block dimension reach. Implied by [[S35656]] and by "every optimal decomposition satisfies UD".

By the flat dichotomy [[S35660]], the $\gamma=\frac12$ form (with a logarithm) follows if, in some near-optimal decomposition, every triple has a covering term whose face carries no identically cancelling set of full terms and is covered by partial terms in fewer than $2^{\dim}/\mathcal B(|T|)-1$ points. The one-block sieve scheme ([[S34880]](ii)) and the cap [[S35662]] show that this needs a reason why the partial terms cannot be few.

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Sections 1.3 and 2.

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35750 (referee).
