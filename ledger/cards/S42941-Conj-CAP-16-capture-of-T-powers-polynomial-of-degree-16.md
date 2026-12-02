---
id: S42941
aliases: [S42941]
kind: conjecture
title: Conj CAP_16 - a d-dimensional stabilizer span captures at most A d^16 F^n of T^n (capture exponent at most 16)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S42940]
assumes: []
concludes: []
related: [S41673, S42122, S41810, S42942, S42944, S42946, S42948]
proofs: []
referees: []
superseded_by:
tags: [T-state, capture, open]
lean:
statement_sha: 55455265d8d12741
---

## Statement

With $f^*$ as in [[S42940]], there is a constant $A>0$ with $f^*(d)\le Ad^{16}$ for every $d\ge1$.

## Description

By [[S42942]] this is the same as $a^*\le16$ for the capture exponent $a^*$, and then $f^*(d)\le d^{16}$.
- It implies [[S41810]] ([[S42944]]): $\chi(T^{\otimes n})\ge2^{\beta n/16}$ with $\beta=\log_2(1/\cos^2(\pi/8))$ and $\beta/16=0.01428>7/500$. Any degree below $\beta/0.014=16.32$ would do.
- It implies [[S42940]] ([[S42945]]), hence TE and [[S41800]].
- It is implied by [[S42122]] ([[S42946]]) and by SA_T [[S41673]] ([[S42948]]).

So it is a hypothesis about $T^{\otimes n}$ alone, weaker than both, that reaches both goals.

## Evidence

`attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`.

## History

- 2026-12-02 stated by agent D (claim PR #89, ids S42940-S42979).
