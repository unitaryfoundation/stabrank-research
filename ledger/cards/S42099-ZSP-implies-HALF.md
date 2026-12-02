---
id: S42099
aliases: [S42099]
kind: theorem
title: ZSP implies HALF - the zero-sum packing bound for products of fused T states, at n = (1,...,1), gives the floor(k/2) affine-cost bound for images of k T states
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42094-half-pairing
uses: [S42260]
assumes: [S42098]
concludes: [S42094]
related: [S42095, S42097, S42096]
proofs: [attacks/auto-S42094-half-pairing/README.md#04-zero-sum]
referees: [attacks/auto-S42094-half-pairing/referees.md#07-referee-s42099]
tags: [T-count, T-state, barrier, reduction]
statement_sha: 44d02f766229ddae
---

## Statement

If the conjecture [[S42098]] holds for $\mathbf n=(1,\dots,1)$ (with $k$ ones) for every $k\ge1$, then the conjecture [[S42094]] holds.

## Description

$\Psi_1=(1+\omega)|{+}\rangle+(1-\omega)|{-}\rangle=\sqrt2\,(|0\rangle+\omega|1\rangle)$ is a nonzero multiple of $|T\rangle$. So the postselected-Clifford images of $\Psi_1^{\otimes k}$ and of $|T\rangle^{\otimes k}$ coincide up to nonzero scalars, and so do their supports and affine costs. A set $S$ with $\sum_{j\in S}\varepsilon_j\cdot1=0$ has even nonzero size, hence at least two elements. So disjoint such sets number at most $\lfloor k/2\rfloor$, i.e. $\pi(1^k)\le\lfloor k/2\rfloor$. Then [[S42098]] at $(1^k)$ gives exactly the bound of [[S42094]]. For $k=0$, [[S42094]] is trivial: the image of the empty product is a stabilizer vector, whose support is affine, so the cost is $0$.

The reduction is short. Its point is that ZSP, unlike HALF, is closed under the fusions that a pairing induction produces, and it is checked well beyond $T$-only inputs ([[S42100]]).

## Evidence

`attacks/auto-S42094-half-pairing/README.md#04-zero-sum` (Lemma Z).

## History

- 2026-12-02 Proved by agent B (round `attacks/auto-S42094-half-pairing`); awaiting a referee.
- 2026-12-02 Refereed Correct by a fresh-context subagent (`attacks/auto-S42094-half-pairing/referees.md#07-referee-s42099`). The anchor of its proof pointer was missing until the round was folded; the fold has since added it.
