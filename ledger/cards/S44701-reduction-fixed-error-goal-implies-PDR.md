---
id: S44701
aliases: [S44701]
kind: theorem
title: reduction - the fixed-error goal S41800 implies PDR (S42232) for every C > 0, so PDR is equivalent to the goal
status: proved
priority: normal
date: 2026-12-03
round: attacks/auto-S42232-pdr-equivalence
uses: [S0040, S44700]
assumes: [S41800]
concludes: [S42232]
related: [S42233, S42234, S43942, S42231]
proofs: [attacks/auto-S42232-pdr-equivalence/01-pdr-equivalence.md]
referees: []
superseded_by:
tags: [reduction, pauli-spectrum, approximate-rank, T-state]
lean:
statement_sha: 21082cd3f1ef33de
---

## Statement

Suppose [[S41800]] holds with constants $\delta_0\in(0,1)$ and $\epsilon>0$, that is, $\chi_{\delta_0}(T^{\otimes n})\ge n^{2+\epsilon}$ for all $n\ge n_0$. Then for every $C>0$ and every $n\ge\max\big(n_0,(152/\delta_0^2)^{1/C}\big)$,
$$\chi^\Xi_{n^{-C}}(T^{\otimes n})\ge n^{2+\epsilon},$$
with $\chi^\Xi$ as in [[S42231]]. In particular [[S42232]] holds, with every $C>0$ and the same $\epsilon$.

## Description

**Proof.** Put $t=n^{-C}$. Then $152t\le\delta_0^2<1$, so the lower bound of [[S44700]] applies, and $\chi_\delta$ is nonincreasing in $\delta$ ([[S0040]]):
$$\chi^\Xi_{n^{-C}}(T^{\otimes n})\ge\chi_{\sqrt{152t}}(T^{\otimes n})\ge\chi_{\delta_0}(T^{\otimes n})\ge n^{2+\epsilon}.$$

With the refereed converse [[S42233]] (PDR with some $C$ gives S41800 at $\delta=\frac14$), PDR is equivalent to the goal. It is the goal restated, not an easier or harder route.

The same argument at constant total variation needs no error reduction: S41800 holds if and only if there are $t_0>0$ and $\epsilon>0$ with $\chi^\Xi_{t_0}(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$. The forward direction is this card with $t_0\le\delta_0^2/152$; the backward one is the upper bound of [[S44700]] at $\delta=t_0/\sqrt2$, which needs $t_0<\sqrt2$, and that holds automatically since $\chi^\Xi_t=1$ once $t\ge1$. See the proof file, Remark 2.

[[S42234]] flagged this converse as waiting for PR 102. The uniform constant of [[S43942]] removes the factor $n$ of S42234, which would otherwise force $C>1$.

## Evidence

Proof file: `attacks/auto-S42232-pdr-equivalence/01-pdr-equivalence.md`, Theorem B.

## History

- 2026-12-03 proved by agent C (claim S42232, PR 146, ids S44700-S44739).
