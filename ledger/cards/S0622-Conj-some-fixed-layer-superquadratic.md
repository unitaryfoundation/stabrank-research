---
id: S0622
aliases: [S0622]
kind: conjecture
title: Conj - some fixed Dicke layer k has exact chi(D^n_k) >= n^(2+eps)
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S0045, S0023, S0303, S0351, S0623]
proofs: []
referees: []
superseded_by:
tags: [Dicke, exact, lower-bound, open, general-k]
lean:
statement_sha: 107ee1c8a190261e
---

## Statement

There are an integer $k\ge3$ and $\epsilon>0$ such that $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank).

## Description

The layer-free form of the working goal [[S0045]] (which is the case $k=5$). It is what the general-$k$ reductions of round 29 conclude: the exchange route may now pick the layer, and a depth law of exponent $\theta$ for $0/1$ targets works at any $k>2/(1-2\theta)$ ([[S0626]], [[S0628]]). It implies the goal [[S0023]] by [[S0623]] (instance of [[S0303]]). [[S0045]] implies it; it is implied by $c^\ast_k>0$ for some $k\ge3$ ([[S0352]], [[S0351]]).

## Evidence

`attacks/round29-depth/01-general-k.md` §3, §4.

## History

- 2026-10-10 created in round 29 by route 01.
