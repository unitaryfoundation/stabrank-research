---
id: S48044
aliases: [S48044]
kind: theorem
title: "An exponentially growing additive saving over rescaled independent sampling for T powers"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043]
assumes: []
concludes: []
related: [S48042, S41670]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 6e934c0f9d4a1826
---

## Statement

Write $\xi=4-2\sqrt2$, $\kappa=\log_2\xi$, $\lambda=\log_2(3+2\sqrt2)$. Take $u\in(0,1/2)$ with $h_2(u)=\kappa$, where $h_2$ is binary entropy. Put $\sigma=\kappa-\lambda u=0.134307035\ldots$ and $\beta=\lambda/(2h_2'(u))=0.270472655\ldots$. For every fixed Euclidean error $0<\delta<1$, with $a=(1-\delta^2)/\delta^2$,
$$
 \chi_\delta(T^{\otimes n})\le R_n(\delta)
 \le a(\xi^n-1)-\Omega_\delta(n^{-\beta}2^{\sigma n}).
$$

## Description

NORM-BASED. The radius where the ball has size of order $\xi^n$ contributes the stated saving in [[S48043]]. The leading upper exponent remains $\kappa$.

## Evidence

Section 4 and the rational enclosures in verify.py.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
