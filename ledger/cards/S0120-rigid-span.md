---
id: S0120
aliases: [S0120]
kind: definition
title: rigid span (exactly dim V stabilizer rays) and lattice-rigid basis
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100]
related: [S0101, S0105, S0107]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, rigid]
statement_sha: ffd2b0a376db9c56
---

## Statement

A stabilizer-spanned subspace $V\subseteq\mathbb Q(i)^{2^n}$ with $\dim V=M$ is *rigid* if $|\Sigma(V)|=M$, i.e. $V$ contains exactly $M$ stabilizer rays (its stabilizer basis is unique up to scalars). A stabilizer basis $B$ of $V$ is *lattice-rigid* if $L_S(V)=L_B$, i.e. every stabilizer state of $V$ is an $R$-combination of $B$ (this is "lattice-maximal" in [[S0101]]).

## Description

Rigidity is the extreme case in which basis exchange inside $V$ is impossible: the unique basis is lattice-rigid and every integral $t\in V$ has $e^{\min}(V,t)=e(B,t)$. Lattice-rigidity is a property of the pair $(V,B)$ and every $V$ has a lattice-rigid basis (Nakayama, [[S0101]]), so it is never an obstruction by itself; the invariant that measures the obstruction is $a_{\max}(V)$ ([[S0100]]). Rigidity is a Clifford invariant (Cliffords permute stabilizer rays); the lattices and $a_{\max}$ are computational-frame quantities. Route 02 of round 25 (`attacks/round25-exchange/02-rigid-spans.md`, §1) relates the two notions and shows "rigid $\Rightarrow$ shallow" means $a_{\max}(V)\le f(\dim V)$ for rigid $V$.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` §1 (Def 1.1, Prop 1.2).

## History

- 2026-10-02 created in round 25 by agent 02.
