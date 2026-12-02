---
id: S42940
aliases: [S42940]
kind: conjecture
title: Conj CAP_poly - a d-dimensional stabilizer span captures at most A d^C F^n of T^n, independent of n (finite capture exponent)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41673, S42120, S42941, S42942, S42943, S41583, S41819, S2305]
proofs: []
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, open]
lean:
statement_sha: d560e67ad177d14d
---

## Statement

Let $F=\cos^2(\pi/8)$ and, for $d\ge1$, let $f^*(d)=\sup_n\sup_W\|P_WT^{\otimes n}\|^2/F^n$, the inner supremum over $n$-qubit stabilizer spans $W$ (spans of stabilizer states) of dimension $d$. There are constants $A>0$ and $C$ with $f^*(d)\le Ad^C$ for every $d\ge1$.

## Description

$f^*$ is supermultiplicative, because capture of $T^{\otimes n}$ is exactly multiplicative on tensor products of spans. So this is the same as finiteness of the capture exponent $a^*=\sup_{d\ge2}\log_2f^*(d)/\log_2d$, and then $f^*(d)\le d^{a^*}$ ([[S42942]]).
- It implies TE ([[S41583]]) through [[S42943]], hence [[S41800]], with exponential approximate rank $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$ at every $\delta<1$, where $\beta=\log_2(1/F)$.
- It is implied by a positive answer to [[S42120]] ([[S42947]]) and by CAP_16 ([[S42941]], [[S42945]]).
- Known: $a^*\ge1$, and SA_T ([[S41673]]) is $a^*=1$. Also $f^*(1)=1$ and $f^*(2)=2$: the latter is $\le2$ by [[S41819]](1) and $\ge2$ by [[S42942]](1). The only proved bound for general $d$ is $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ ([[S2305]](1)).
- It implies CAP_gamma (S42900, pull request 87) for every $\gamma\in(0,\frac12)$.

## Evidence

`attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`.

## History

- 2026-12-02 stated by agent D (claim PR #89, ids S42940-S42979).
- 2026-12-02 Description corrected on the referee's word (`attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948`): $f^*(1)=1$ and $f^*(2)=2$ added, the general-$d$ bound qualified, and $\beta$ defined. Status unchanged.
