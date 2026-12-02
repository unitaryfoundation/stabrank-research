---
id: S42900
aliases: [S42900]
kind: conjecture
title: Conj CAP_gamma - a d-dimensional stabilizer span captures at most 2^(C d^gamma) F^n of T^n, gamma < 1/2, independent of n
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-merge-bound
uses: [S0001, S41671]
assumes: []
concludes: []
related: [S41673, S39565, S2305, S41800, S42901, S42902, S4550, S41819]
proofs: []
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification, open]
lean:
statement_sha: 9091be18ec7b1bf4
---

## Statement

Let $F=\cos^2(\pi/8)$ and, for $d\ge1$, let $f^*(d)=\sup_n\sup_W\mathrm{cap}_W(T^{\otimes n})/F^n$, the inner supremum over $n$-qubit stabilizer spans $W$ of dimension $d$ ($\mathrm{cap}_W$ as in [[S41671]]). There are $\gamma<\frac12$ and $C$ such that $\log_2f^*(d)\le Cd^\gamma$ for all $d\ge1$.

## Description

The capture form of EXT_gamma ([[S39565]]), restricted to the one vector $T^{\otimes n}$.
- It implies [[S41800]] at every constant error ([[S42901]], through [[S41671]]).
- It is implied by [[S39565]] ([[S42902]]: $f^*(d)\le\mathcal S_{\rm opt}(d)$) and by SA_T ([[S41673]]: $f^*(d)\le d$).

Known: $f^*(1)=1$ ([[S4550]] with its equality case); $f^*(2)=2$, where $\le2$ is [[S41819]](1) and $\ge2$ holds as a supremum, from $\mathrm{span}(|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k})$, which captures at least $2F^k/(1+2^{-k/2})$; and $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ from [[S2305]](1), since $F_S(T^{\otimes n})=F^n$ ([[S4550]]). That is $\gamma=\frac12$ up to the logarithm, the exponent the goal needs to beat. A greedy merging of close stabilizer states into codes gives only $2^{O(d\log d)}$ (`attacks/auto-S41673-merge-bound/README.md#01-merge-bound`, Theorem 1, superseded by [[S2305]]).

## Evidence

`attacks/auto-S41673-merge-bound/README.md#01-merge-bound`, Section 4.

## History

- 2026-12-02 stated by agent D (claim PR #87, ids S42900-S42939).
- 2026-12-02 Description corrected on the referee's word (`attacks/auto-S41673-merge-bound/referees.md#02-referee-s42901-s42902`): the citation of [[S41819]] covers only $f^*(2)\le2$; the lower bound and the [[S4550]] citations added. Status unchanged.
