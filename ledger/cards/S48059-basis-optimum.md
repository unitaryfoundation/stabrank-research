---
id: S48059
aliases: [S48059]
kind: proposition
title: "The best full-list saving from the even-sum estimate on a basis"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48050]
assumes: []
concludes: []
related: [S48051, S48052]
proofs: [attacks/auto-S48042-adaptive-sampling/RADIAL.md, attacks/auto-S48042-adaptive-sampling/BASIS.md, attacks/auto-S48042-adaptive-sampling/verify_radial_rate.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: def5795a95335b5d
---

## Statement

Take $t=3-2\sqrt2$, $\xi=1+t$, $w(x)=t^{|x|}$ for $x\ne0$ and $w(0)=0$. Let $L=2^r=\Theta(\xi^n)$, $p=2/L$, $h_2(u)=\log_2\xi$ with $0<u<1/2$, and $B=\ln(2/\xi)+u\ln t$. Define
$$
 H_n=\max\left\{\sum_{x\ne0}a_x w(x):0\le a_x\le1,\quad p\sum a_x\le Bn\right\}.
$$
The supremum over proposal probabilities of the certificate $\sum a_x w(x)-(D_1+D_2)/p$ with $D_1$ as in [[S48050]] and $0\le D_2\le D_1$ is $(1+o(1))H_n$.

## Description

The necessary proposal volume comes from a single even power in the character sum. A smaller volume concentrated on the shortest words attains the same asymptotic value.

## Evidence

RADIAL.md Sections 1–2 prove the two estimates on sums of independent proposals and both directions of the optimization. The comparison is with the stated certificate.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
