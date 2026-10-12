---
id: S0751
aliases: [S0751]
kind: question
title: Q - is the sieve target 1_{|x| = 1 mod 4} shallow (depth 0 or 1) in some stabilizer span of dimension poly(n)?
status: deprecated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0741]
related: [S0182, S0403, S0743, S0746, S0588, S0824, S0822]
proofs: []
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by: S0824
tags: [question, exchange, relaxed, sieve, 0/1-target]
statement_sha: 9603508cae25c1c3
---

## Statement

For $n\ge7$ and $t_2=\mathbf 1_{\{|x|\equiv1\ (4)\}}\subseteq\mathbb F_2^n$ (where $e^{\min}(t_2)=e^{(2)}(t_2)=2$, [[S0182]], [[S0403]]), is $e^{(K)}(t_2)\le1$ for some $K=n^{O(1)}$, and is it $0$?

## Description

Round 29 route 07, Question 6.2. The support has about $2^{n-2}$ points, so point states do not settle it. The $0/1$ records of rank $3$ lose their depth with one or three extra states ([[S0743]](4)). The sieve target is the simplest $0/1$ target where no polynomial enlargement is known to help. A negative answer would be the first $0/1$ target whose depth survives every polynomial enlargement, a small-scale witness against the $0/1$ form of [[S0746]]. A positive answer would give the sieve-pair analogue of what [[S0745]] needs for the layer. The towers $t_2^{(n_0)\otimes m}$ at fixed $n_0$ are already relaxed-depth $0$ at dimension $|\mathrm{supp}\,t_2|^m=M^{O(1)}$, by point states and the tensor clause of [[S0743]](1); for $n_0=7$ that is $28^m$. So S0751 is only about growing $n$.

## Evidence

`attacks/round29-depth/07-target-lever.md` §6, Question 6.2.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): vacuous sieve-tower sentence replaced.
- 2026-10-10 answered **yes** by round 29 route 11 (referee route 18): the sieve target reaches relaxed depth $0$ at dimension $\lfloor(n+1)/2\rfloor$ and not below $\lfloor(n-1)/2\rfloor$ ([[S0824]], via the ladder [[S0822]]). Deprecated, superseded by [[S0824]].
