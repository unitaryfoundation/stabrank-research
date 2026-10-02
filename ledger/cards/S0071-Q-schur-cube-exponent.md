---
id: S0071
aliases: [S0071]
kind: question
title: Target 4.2 / Conj 5.5: Schur-power exponent alpha < k/2 for divisible codes
status: stated
priority: parked
date: 2026-09-28
round: attacks/round23-capture
uses: [S0041]
related: [S0048, S0070]
tags: [exact, coding-theory, open]
statement_sha: e77116e5f2393d65
---

## Statement

For a projective binary code $C$ of length $\ell\le(1+s)2^L$ with all weights divisible by $2^{L-1}$, is $\dim C^{*k}\le(\ell/2^L)\,D_k(\log\ell)\,\mathrm{polylog}$ (Conj 5.5), or at least $h_Q(k)\le c^\alpha\,\mathrm{polylog}$ with $\alpha<k/2$ (Target 4.2)?

## Description

The 49 → 55 → 57 chain of round 23: tilings reduce to Schur powers of divisible codes (Thm 5.4), $k=1$ is the divisible-code maximum-dimension problem (Thm 1.2, constant 2; Liu 2010 has an exact bound, unverified). **Parked 2026-09-29:** the closure lemma [[S0047]] proves the tiling theorem [[S0048]] directly, so this is a side question in coding theory; barriers in [[S0070]]. Literature: S. Kurz, *Divisible Codes*, arXiv:2112.11763.

## Evidence

`attacks/round23-capture/REPORT.md` (Routes 49b, 54, 55, 56, 57).

## History

- 2026-10-02 card created (backfill of round 23), parked (bypassed by the closure lemma).
