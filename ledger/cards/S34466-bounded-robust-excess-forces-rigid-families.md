---
id: S34466
aliases: [S34466]
kind: proposition
title: if the robust excess D(b) equals D(b-2), optimal 2-robust families of W_b are rigid - no shared signed X-Pauli, exact Gauss-sum overlaps, a low-dimensional hub in every circuit
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33002, S33530, S34460, S34461]
related: [S34468, S33065, S33532]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md]
referees: []
superseded_by: S34700
tags: [W-state, robust-rank, structure, stability]
lean:
statement_sha: a4389d10d45d027e
---

## Statement

Let $b\ge3$ with $D(b)=D(b-2)$, where $D(b)=\chi^{(2)}(W_b)-\lceil b/2\rceil$, and let $M$ be a $2$-admissible family for $W_b$ of size $\chi^{(2)}(W_b)$ with all members supported on odd strings. Then:
- (a) every Pauli projector with nonzero $X$-part, and every two-coordinate fold of [[S33002]], kills at most one member;
- (b) two members $t\ne t'$ with $\langle t,t'\rangle\ne0$ satisfy $|\langle t,t'\rangle|=|A_t\cap A_{t'}|^{1/2}$ ($A$ = support);
- (c) every circuit $C\subseteq M$ contains a member $t$ of support dimension $d_t\le2\log_2(|C|-1)$ with at least $2^{d_t/2}$ non-orthogonal partners in $C$.

If $D$ is bounded, the hypothesis holds for all large $b$ of each parity.

## Description

Line 59, Proposition 13.
- (a) is the robust peel of [[S34460]] at zero gain.
- (b) is the proof of [[S33530]] (b), which needs only (a).
- (c) comes from the null vector of the Gram matrix of a circuit.

This is the structure an adversary must realise for every large $b$ to keep $D$ bounded. A proof that $D\to\infty$ must exclude such families. The optimal family for $W_7$ of [[S34463]] has $D(7)=D(5)$, so it is of this kind.

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Section 1.7.

## History

- 2026-11-22 created in round 52 by line 59; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34700 (referee).
