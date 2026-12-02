---
id: S42863
aliases: [S42863]
kind: theorem
title: SA_T in every dimension d for spans of pairwise far stabilizer states, d(d-1) max overlap <= (d - #top)(1 - theta); distance 2 log2(d-1) + 3.3451 suffices
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-far-clusters
uses: [S41819, S42860, S42861, S42862]
related: [S41673, S42042, S41670]
proofs: [attacks/auto-S41673-far-clusters/README.md#01-far-clusters]
referees: [attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: dacf43e39d416658
---

## Statement

Let $F=\cos^2(\pi/8)$, $\theta=12-8\sqrt2$, $n\ge2$, $d\ge2$, and let $s_1,\dots,s_d$ be $n$-qubit stabilizer states of which $\tau$ lie in $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$. If $t=\max_{i\ne j}|\langle s_i|s_j\rangle|$ satisfies
$$d(d-1)\,t\ \le\ (d-\tau)(1-\theta),$$
then $W=\mathrm{span}(s_1,\dots,s_d)$ has dimension $d$ and $\mathrm{cap}_W(T^{\otimes n})\le dF^n$. In particular this holds when no $s_i$ is in $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ and every non-orthogonal pair has $n-\mathrm{rank}(G(s_i)\cap G(s_j))\ge2\log_2(d-1)+3.3451$.

## Description

[[S42862]] with one-dimensional pieces, $\rho=1$ for top and $\rho=\theta$ for non-top states (Theorem 1.1 of the [[S41819]] proof file), and Gershgorin $\lambda\ge1-(d-1)t$. Overlaps of stabilizer states are $0$ or $2^{-m/2}$. So a $d$-dimensional counterexample to SA_T ([[S41673]]) has two non-orthogonal stabilizer states at distance below $2\log_2(d-1)+3.3451$; at $d=3$ this is $m\le5$. NORM-BASED. Proof: `attacks/auto-S41673-far-clusters/README.md#01-far-clusters`, Section 3, Corollary D.

## Evidence

Proof file, Corollary D.

## History

- 2026-12-02 created by agent D (claim PR #85, ids S42860-S42899).
- 2026-12-02 refereed Correct with minor fixes (`attacks/auto-S41673-far-clusters/referees.md#02-referee-s42860-s42863`): S42861 added to `uses` (the overlap formula behind the "In particular" sentence); the proof file's digits corrected to $3.345007$, which leaves the stated constant $3.3451$ valid.
