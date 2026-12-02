---
id: S43110
aliases: [S43110]
kind: conjecture
title: Conj EXT_3 - rank-extent of degree 3, xi(v) <= A k^3 ||v||^2 whenever chi(v) <= k
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S43105-degree-thresholds
uses: [S0001, S2301]
related: [S42120, S42122, S42121, S42214, S43106, S43105]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, conjecture, open]
lean:
statement_sha: b484048e84539738
---

## Statement

There is a constant $A\ge1$ such that every nonzero vector $|v\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, with $\chi(|v\rangle)\le k$ satisfies $\xi(|v\rangle)\le Ak^3\||v\rangle\|^2$, with $\xi$ the stabilizer extent of [[S2301]].

## Description

The positive answer to [[S42120]] with degree 3. The Statement holds for every integer $k\ge1$ (it is used at $k=\chi(v)$). It implies the fidelity conjecture FID_3 [[S43106]] ([[S43111]]), hence the goal [[S43105]] ([[S43107]]). Directly, [[S42121]](2) at $\delta=0$, $C=3$ gives the same exponent $\log_2(4-2\sqrt2)/3=0.07615$. It is degree 3 because degree $C$ reaches $0.07$ exactly when $C\le3.2635$. It strengthens [[S42122]] (degree 16).

The known floor is $\log_2(12/5)=1.263$: [[S42214]] gives $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$. So the window is $[1.263,3.26]$.

## Evidence

`attacks/auto-S43105-degree-thresholds/README.md#01-thresholds`.

## History

- 2026-12-02 stated by agent D (claim S43105, PR 104).
