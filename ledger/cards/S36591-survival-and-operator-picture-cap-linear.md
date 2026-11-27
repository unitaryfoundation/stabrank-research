---
id: S36591
aliases: [S36591]
kind: proposition
title: survival counts plus the operator picture across A|B are capped at O(m) - random states plus the Bell ladder Lambda_0..Lambda_m meet survival, Kraft at every threshold, S35901, the dichotomy S35903 and graded Sylvester
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S36590]
assumes: []
concludes: []
related: [S35901, S35902, S35903, S35904, S35906, S35780, S35782, S1125]
proofs: [attacks/round55-beyond-linear/04-global-count.md]
referees: []
superseded_by: S36632
tags: [barrier, second-layer, operator-picture, NORM-BASED, survival-count, round55]
lean:
statement_sha: 3b82047ad28a4030
---

## Statement

Let $|A|=|B|=m$, $n=2m$, pair $i\in A$ with $i\in B$, and $\Lambda_r=|\Phi_2\rangle^{\otimes r}\otimes|00\rangle^{\otimes(m-r)}$ (Schmidt exponent $r$ across $A|B$, $B$-support dimension $r$). Let $T^*$ be the multiset of [[S36590]](c) on $n$ qubits and $T^{**}=T^*\cup\{\Lambda_0,\dots,\Lambda_m\}\cup\{\Lambda_m\}$, so $|T^{**}|=O(m)$. Then $T^{**}$ satisfies every survival count of type $(k_0,k_1)$ with values $\le4n$; the Kraft inequality of S35902(a) across $A|B$ at every $\rho$ for every $R_X\ge1$; the bound of S35901 (vacuously); the dichotomy S35903(1) (its hypothesis fails at every level $D<m$); and graded Sylvester S35904 across $A|B$.

## Description

Kraft: $1+\sum_{r<\rho}2^r=2^\rho$. Dichotomy: $\Lambda_{D+1}$ is a wall term. Sylvester: $\sum2^{r_s}\ge2^{m+1}$. So no argument that combines survival counts of bounded complexity with the stable-rank inequalities across the block cut proves more than $\gamma(m,m)\ge O(m)$. The two halves are met by different terms: survival by near-maximally entangled random states, uncertainty by a thin ladder. The per-map form of uncertainty (S36593, Lemma 4 there) charges both to the same terms and is not met by $T^{**}$ (sketch in the proof file).

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 1.2 (Theorem 2), Section 1.4.

## History

- 2026-11-22 created in round 55 by line 04.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); deprecated in favour of S36632 (referee).
