---
id: S33710
aliases: [S33710]
kind: theorem
title: shortened odd Hamming terms - the covering-plus-slice counting LP for D^n_3 has value below 2n at every length n outside four values per dyadic block
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33563]
assumes: []
concludes: []
related: [S33286, S33300, S33562, S33565]
proofs: [attacks/round52-first-rungs/36-referee-31.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, barrier, restricted-class]
lean:
statement_sha: 40c400a02daa20f2
---

## Statement

Let $m\ge4$ and $2^{m-1}+4\le n\le2^m-1$. There is a nonnegative weighting $w$ of stabilizer states on $n$ qubits, each with support $A_s$ whose direction space contains no nonzero vector of weight $\le2$, of total weight $2^m-3$, such that every $x$ with $|x|=3$ has $\sum_{s:x\in A_s}w(s)=1$ and every set $J\subseteq[n]$ with $|J|\le3$ has $\sum_{s:A_s\cap\{x_J=1\}\ne\emptyset}w(s)=2^m-3$.

## Description

Extends the barrier of [[S33563]] (proved there only at $n=2^m-1$) to all lengths except $n\in\{2^{m-1},\dots,2^{m-1}+3\}$. Take the uniform weighting of all relabellings of the odd Hamming half $A_H$ on $N=2^m-1$ coordinates (total $N-2$), restrict each to $x_R=0$ for a fixed $R$ with $|R|=N-n$ and delete $R$. Covering weight $1$ per triple survives because target points have $x_R=0$. The dual of the direction space of $A_H$ is the simplex code plus $\mathbf 1$, of minimum weight $2^{m-1}-1$, and $|J\cup R|\le2^{m-1}-2$, so the coordinates on $J\cup R$ are onto from $A_H$ and every shortened copy meets every slice $\{x_J=1\}$. Consequence: any lower bound on $\chi(D^n_3)$, or on the singleton class of [[S33565]], that follows only from covering and from lower bounds on the number of terms meeting each slice $\{x_J=1\}$, $|J|\le3$, with floors at most $2^m-3$ (all proved floors are), is below $2n$ at these lengths. So the reach and slice-incidence routes ([[S33286]], [[S33300]]) need a junk argument at essentially every length, not only at $n=2^m-1$.

## Evidence

`attacks/round52-first-rungs/36-referee-31.md`, Section 3.4 (Shortening).

## History

- 2026-11-22 created in round 52 by referee line 36 (scope fix for the barrier of S33563, line 31).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
