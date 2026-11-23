---
id: S34134
aliases: [S34134]
kind: proposition
title: face-local cancellation identity, the junk of a dimension-D covering term on a triple face is cancelled by D face-confined stabilizer states
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
related: [S34131, S34135]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md]
referees: []
superseded_by: S34372
tags: [Dicke, junk, barrier, third-layer]
lean:
statement_sha: 12979055fc8ff276
---

## Statement

Let $U\le\mathbb F_2^m$ be a linear subspace of dimension $D$ and $q$ a $\mathbb Z_4$-valued quadratic form on $U$ with $q(0)=0$, so that $\omega^q\mathbf 1_U$ is a stabilizer state. There are affine subspaces $C_1,\dots,C_D\subseteq U\setminus\{0\}$, each cut out of $U$ by coordinate equations, with $e_0=\omega^q\mathbf 1_U-\sum_{i=1}^D\omega^q\mathbf 1_{C_i}$, and every $\omega^q\mathbf 1_{C_i}$ is a stabilizer state.

## Description

With pivot coordinates $p_1,\dots,p_D$ of $U$, set $C_i=\{u\in U:u_{p_1}=\dots=u_{p_{i-1}}=0,\ u_{p_i}=1\}$; these partition $U\setminus0$. On a triple face of $D^n_3$ the target is $e_0$, so the junk of a single covering term is paid for on that face by $D\le n-3$ terms that cover nothing. Per-face accounting of junk therefore cannot force more than linearly many terms. The cancellation that could give a superlinear bound has to be global, with the same coefficients across faces; see [[S34131]] and [[S34135]].

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C5.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34372 (referee).
