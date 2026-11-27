---
id: S3645
aliases: [S3645]
kind: conjecture
title: Hilbert subcompleteness of the quadratic-budget ambient-pruned remainder at k = 5
status: stated
priority: parked
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S2940, S3640, S3644]
assumes: []
concludes: []
related: [S3286, S3646, S0045, S3106]
proofs: []
referees: []
superseded_by:
tags: [conjecture, dicke-layer, k5, leader-pair]
lean:
statement_sha: f6b8f0a817b8503b
---

## Statement

There are $\delta\in(0,1)$, $\epsilon\in(0,\frac12)$ and $n_0$ such that for every $n\ge n_0$ and every exact decomposition $\mathbf 1_{\Lambda_5}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(i)$ and $M\le n^{2+\epsilon}$, at $e_{\mathrm{sh}}=0$, $T=a_N+17$ and $d_2=T$ the remainder $\mathcal E^{(2)}(d_2)$ of S3644 satisfies
$$h_{\mathcal E^{(2)}(d_2)}(5)\le(1-\delta)\binom n5.$$

## Description

The honest form of the $k=5$ hypothesis of S3286. The remainder keeps the ambient-low 3-cells and 4-cells on high pairs and $\mathrm{Ov}_5$, so nothing is dropped from the budget; the set $\mathcal R^{(3)}_{\mathrm{non\text-hub}}$ and the hub conditions of S3286 are gone. The count is the Hilbert function of S0047 on a subset of $\mathbb F_2^n$, not a layer count.

Like S3642 this is implied by its conclusion (it holds vacuously if $\chi(D^n_5)>n^{2+\epsilon}$), so it is equivalent to S0045 with $\epsilon<\frac12$. It records the shape of the obstruction, not an independent weakening.

## Evidence

Stated in `attacks/round35-repair/succ-0203-note.md`, section 4. No evidence in either direction.

## History

- 2026-10-30 created in round 35 by agent succ-0203, as the hypothesis of S3646, replacing the hypothesis of S3286 at $k=5$.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
