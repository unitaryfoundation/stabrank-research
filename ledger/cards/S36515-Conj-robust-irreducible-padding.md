---
id: S36515
aliases: [S36515]
kind: conjecture
title: RIP robust irreducible padding - every split-reduced decomposition of W_a (x) W_b can be padded by a constant factor so that, after a random restriction and split reduction, no term of dimension above C log K is R5-free on its support
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S36514]
assumes: []
concludes: []
related: [S36512, S36513, S35822, S1125]
proofs: []
referees: []
superseded_by: S36720
tags: [restriction, padding, adversary, open, second-layer]
lean:
statement_sha: 9409eac71bae4dce
---

## Statement

There is a constant $C\ge1$ such that for all $a,b\ge1$, every $q\in(0,1)$ and every decomposition $T$ of $W_a\otimes W_b$ with $K$ terms in which every hyperplane pair of terms (in the sense of [[S36514]]) is a pair of halves, there is a decomposition $T^\flat$ of $W_a\otimes W_b$ with $|T^\flat|\le CK$ and the same property, such that with probability at least $\frac12$ over the random set $R$ containing each qubit independently with probability $1-q$, the decomposition obtained from the merged restriction of $T^\flat$ to $x_R=0$ by the rewriting of [[S36514]](c) has no term of support dimension $\ge C\log_2(2K)$ that shares no Hermitian Pauli of $X$-weight $\ge3$ with another term whose support meets its own.

## Description

Decides whether the random-restriction route to a lonely high-dimensional term (round 55 line 02, target (a)) survives the split-reduction normal form. If RIP holds, the argument of [[S36513]](iii) goes through verbatim with the factor $C$: "restrict, split-reduce, find a lonely term" for all split-reduced decompositions of bounded size is again the lower bound itself, and the route can only work through optimality. If RIP fails, the failure exhibits split-reduced decompositions all of whose partnerships are fragile under random restriction, which is the structure a random-restriction mechanism would exploit. Not a restatement: it contains no lower bound and neither it nor its negation implies a bound on $\chi(W_a\otimes W_b)$. Evidence: the twin padding [[S36512]] works before reduction but is undone by it; robust two-term pads of coordinate-type terms by larger supports do not exist ([[S36514]]); robust pads with three or more extra terms and no hyperplane pairs were not found or excluded.

## Evidence

`attacks/round55-beyond-linear/02-random-restrictions.md`, Section 2.

## History

- 2026-11-22 created in round 55 by line 02.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); deprecated in favour of S36720 (referee).
