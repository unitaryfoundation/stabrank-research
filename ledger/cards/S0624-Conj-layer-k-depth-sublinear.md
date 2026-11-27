---
id: S0624
aliases: [S0624]
kind: conjecture
title: Conj - layer-k depth law - e_min(1_{Lambda_k}) <= n^(1-2/k-delta) for some k >= 3, delta > 0
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0041, S0100]
assumes: []
concludes: []
related: [S0112, S0111, S0625, S0621]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open, general-k]
lean:
statement_sha: face25b8a04ebe78
---

## Statement

There are an integer $k\ge3$ and $\delta>0$ such that $e^{\min}(\mathbf 1_{\Lambda_k})\le n^{1-2/k-\delta}$ for all large $n$, where $\mathbf 1_{\Lambda_k}\in\{0,1\}^{2^n}$ is the weight-$k$ layer and $e^{\min}$ is the exchange-minimal depth over rank-attaining spans ([[S0100]]).

## Description

The general-$k$ form of the sufficient condition in [[S0111]]/[[S0112]] (which is $k=5$, $e^{\min}(\mathbf 1_{\Lambda_5})\le\frac15n^{3/5-\epsilon}$). It implies [[S0622]], hence the goal, by [[S0625]]. Because the threshold $1-\frac2k$ tends to $1$, a bound $e^{\min}(\mathbf 1_{\Lambda_k})\le n^{1-\delta}$ at a single layer $k>2/\delta$ suffices. Quantitatively, by [[S0620]] the conjecture gives $\chi(D^n_k)\ge c_k n^{2+k\delta}$; conversely [[S0621]] says every span of the layer of dimension $\le n^{2+\epsilon}$ has depth $\ge\frac1kn^{1-2/k-\epsilon'}$ ($\epsilon'>\epsilon/k$), so the conjecture asserts exactly that rank-attaining spans are not that cheap. Target-specific routes (round 29 route 07) aim at it directly.

## Evidence

`attacks/round29-depth/01-general-k.md` §3, Proposition 3.2.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
