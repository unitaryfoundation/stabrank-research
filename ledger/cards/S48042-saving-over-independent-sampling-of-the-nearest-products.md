---
id: S48042
aliases: [S48042]
kind: question
title: "How many terms can be saved over independent sampling of the nearest product states for T powers?"
status: stated
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S0001, S0040, S41670]
assumes: []
concludes: []
related: [S41671, S41673]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 89d5d54aa3a45e6b
---

## Statement

Let $R_n(\delta)$ be the least number of products with factors $|+\rangle,|+i\rangle$ needed to approximate $T^{\otimes n}$ within Euclidean error $\delta$, allowing arbitrary complex coefficients. Write $\xi=1/\cos^2(\pi/8)$, $a=(1-\delta^2)/\delta^2$. At each fixed $0<\delta<1$ what is the growth rate of the additive saving $\lceil a(\xi^n-1)\rceil-R_n(\delta)$?

## Description

NORM-BASED. The first term is the independent sampling bound after optimizing the overall scalar. The product dictionary in [[S41670]] has the correct leading exponent. Seek a quantitative improvement for the finite upper bound in [[S0040]] by choosing the samples together.

## Evidence

See the research note in this round.

## History

- 2026-12-15 posed.
