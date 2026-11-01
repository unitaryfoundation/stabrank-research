---
id: S0039
aliases: [S0039]
kind: definition
title: E(h), Clifford phases needed to span delta_0 exactly
status: stated
date: 2026-09-28
round: attacks/round23-capture
uses: [S0001]
tags: [definition, capture, exact]
statement_sha: 533f4258aa94faab
---

## Statement

A Clifford phase on $\mathbb F_2^h$ is a function $x\mapsto i^{q(x)}(-1)^{\ell(x)}$ with $q$ a $\mathbb Z_4$-valued quadratic form and $\ell$ linear (a full-support $h$-qubit stabilizer state up to normalisation). $E(h)$ is the least number of Clifford phases whose linear span contains $\delta_0$.

## Description

The exact sub-problem of single-flat point capture ([[S0067]]): 47.1($\epsilon$) implies $E(h)\ge(h/2)^{1/\epsilon}$, so superlinear growth of $E$ is necessary for that route. Known: $E(1..4)=2,2,4,4$, $4\le E(5)\le7$, $E(6)\le7$, $E(6t)\le7^t$, $E(h)\ge h/2+1$ ([[S0068]]). Dual form: $X$-free stabilizer states spanning $|+\rangle^{\otimes h}$.

## Evidence

`attacks/round23-capture/52-exact-delta.md`, `53-compute-E.md`.

## History

- 2026-10-02 card created (backfill of round 23).
- 2026-10-31 Evidence paths: `attacks/round23-capture/52-exact-delta.md`, `attacks/round23-capture/53-compute-E.md`, the latter restored from git. Theorem card: S4532. Round 39 calls this quantity $Q(n)$.
