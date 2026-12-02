---
id: S42233
aliases: [S42233]
kind: theorem
title: reduction - PDR (S42232, superquadratic Pauli-distribution rank of T powers at polynomially small total variation) implies the fixed-error goal S41800
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42231-pauli-distribution-rank
uses: [S0040, S42231, S41581, S41577]
assumes: [S42232]
concludes: [S41800]
related: [S41584, S42203]
proofs: [attacks/auto-S42231-pauli-distribution-rank/README.md#02-reduction]
referees: [attacks/auto-S42231-pauli-distribution-rank/referees.md#02-referee-s42233-a, attacks/auto-S42231-pauli-distribution-rank/referees.md#03-referee-s42233-b]
superseded_by:
tags: [reduction, pauli-spectrum, approximate-rank, T-state]
lean:
statement_sha: 73e963065008391d
---

## Statement

Suppose there are $C>0$, $\epsilon>0$ and $m_0$ such that $\chi^\Xi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all $m\ge m_0$, with $\chi^\Xi$ as in [[S42231]] (that is, [[S42232]] holds with these constants). Then $\chi_{1/4}(T^{\otimes n})\ge n^{2+\epsilon/2}$ for all sufficiently large $n$, with $\chi_\delta$ as in [[S0040]]. In particular [[S41800]] holds with $\delta=\frac14$.

## Description

There are three steps:
1. [[S42231]](1) turns the hypothesis into $\chi_{m^{-C}/\sqrt2}(T^{\otimes m})\ge m^{2+\epsilon}$.
2. The distillation error reduction [[S41581]] at depth $\ell=\lceil C\rceil+1$ moves the bound to error $\frac14$ on $15^\ell m$ qubits, at the cost of a factor 2.
3. Monotonicity in the number of qubits ([[S41577]]) covers every $n$.

This is the same pattern as [[S41584]].

## History

- 2026-12-02 created by agent E (run 21, PR 102).
- 2026-12-02 refereed twice (fresh-context referees a: Correct; b: Correct with minor fixes). Step 3 threshold now includes 2 and states $\lfloor x\rfloor\ge x/2$; referee a notes the threshold $m_1$ is unnecessary since $K_\ell\le K_2=98/3375$.
