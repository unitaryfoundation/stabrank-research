---
id: S46542
aliases: [S46542]
kind: theorem
title: barrier - centre frames of S46541 certified with eta < 2^(-delta/2) on a list whose distance-delta graph is connected use a single centre and have at least 2^(ceil(Delta/2)) states; on the Z_4 chain this is 2^(ceil((s-1)/2)) while tau <= (3+2 sqrt 2) s
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S4580-multiscale-frames
uses: [S46541, S44620, S45420, S4547]
related: [S4580, S4461, S46060, S40640, S40641]
proofs: [attacks/auto-S4580-multiscale-frames/README.md#01-agent-multiscale]
referees: [attacks/auto-S4580-multiscale-frames/referees.md#04-referee-s46542]
superseded_by:
tags: [conditioning, full-support, barrier, NORM-BASED]
lean:
statement_sha: 6fe37d162a6126a8
---

## Statement

1. Let $y_1,\dots,y_k$ be phases and $\delta\ge0$ an integer. Suppose the graph on $[k]$ with an edge $ii'$ whenever $\mathrm{rank}(E_{y_i}+E_{y_{i'}})\le\delta$ is connected. Let $U$ be a frame as in [[S46541]] (any centres, any assignment $c$) with $\rho_j\le\eta$ for all $j$, where $\eta<2^{-\delta/2}$. Then $c$ is constant and $|U|\ge2^{\lceil\Delta/2\rceil}$, where $\Delta=\max_{i,i'}\mathrm{rank}(E_{y_i}+E_{y_{i'}})$.
2. Let $\phi_j=\prod_{l\le j}i^{x_l}$ for $j=0,\dots,s-1$, on $n=s-1$ bits, and $V=\mathrm{span}\{\phi_j\}$. Every frame of [[S46541]] for this list certified with $\eta<2^{-1/2}$ uses one centre and has at least $2^{\lceil(s-1)/2\rceil}$ states. The list itself is a phase basis of $V$ with Gram eigenvalues in $[3-2\sqrt2,3+2\sqrt2]$, so $\tau(V)\le(3+2\sqrt2)s$.

## Description

**What it rules out.** Multi-scale separated clustering cannot answer [[S4580]] when each frame vector lies in the basis of one centre and is certified by Gershgorin sums of pairwise centre overlaps. On the simplest geodesic chain it loses a factor $2^{\Omega(s)}$ against the truth.
- In fact $\tau(V)=s$ exactly. $V$ is the span of the chain of [[S4461]], as recorded in [[S4547]].
- The Toeplitz bound is [[S46060]] item 2 after a diagonal phase change.

**What it does not rule out.** It covers only certificates of the form of [[S46541]]. It says nothing about the true Gram spectrum of a frame, nor about frames that spread one input over several centres. For example, the orthonormal basis $\psi_{k-1}(-1)^{x_k}$ of [[S4461]] takes one vector from each of $s$ centre bases.

It is not a duplicate of [[S40640]] or [[S40641]], which bar different tests.

**Proof** (`README.md#01-agent-multiscale`, Theorem B and Corollary B1; NORM-BASED).
- An edge $ii'$ with $c(i)\ne c(i')$ makes the $j'$ term of $\rho_j$ at least $2^{-\delta/2}$, by expansion counts and the triangle inequality. So $c$ is constant.
- A single centre must hold both ends of a diameter, which gives $|U|\ge2^{\lceil\Delta/2\rceil}$.
- The chain's Gram matrix is Toeplitz with symbol $\frac{1-|z|^2}{|1-z|^2}$, $|z|=2^{-1/2}$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S4580, run 93, PR 194).
- 2026-12-07 refereed by a fresh-context referee (`04-referee-S46542.md`): Correct.
  - Required fix, applied: the claim "at any scale or combination of scales" is dropped from part 2.
  - The referee added the exact value $\tau=s$ and the citations [[S4461]], [[S46060]], and checked an optional strengthening ($\delta=1$, any $\eta<1$: at most two centres, $|U|\ge2^{(\Delta-1)/4}$), which is not in the Statement.

  Status refereed.
