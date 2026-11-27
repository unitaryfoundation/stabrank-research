---
id: S3642
aliases: [S3642]
kind: conjecture
title: Hilbert subcompleteness of the ambient-pruned jump and Ov5 remainder at k = 7
status: stated
priority: parked
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S2940, S3640, S3641]
assumes: []
concludes: []
related: [S3285, S3304, S3103, S3104, S3273, S3569, S3643, S0622]
proofs: []
referees: []
superseded_by:
tags: [conjecture, dicke-layer, k7, 4-cell, jump-cell]
lean:
statement_sha: 3d90d2fe51edbfdb
---

## Statement

There are $\delta\in(0,1)$, $\epsilon\in(0,\frac13)$ and $n_0$ such that for every $n\ge n_0$ and every exact decomposition $\mathbf 1_{\Lambda_7}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(i)$ and $M\le n^{2+\epsilon}$, at $e_{\mathrm{sh}}=0$, $T=a_N+24$ and $d_3=T+3$ the remainder $\mathcal E(d_3)$ of S3641 satisfies
$$h_{\mathcal E(d_3)}(7)\le(1-\delta)\binom n7.$$

## Description

The honest form of the hypothesis of S3285 and of the sufficient condition in S3304(1). It is stated for the Hilbert function of S0047 on the subset $\mathcal E(d_3)$ of $\mathbb F_2^n$, because that is what the closure pairing delivers (referees R11, R15). A bound on the layer count $|\mathcal E(d_3)\cap\Lambda_7|$ would not suffice as the ledger stands.

Relation to S3103. Neither implies the other by a carded argument. S3103 bounds $\mathcal E_4^{\mathrm{strat}}$ at a different threshold, defines $h$ as a layer count, and allows a modification of $Cn^2$ pieces. "S3103 holds" in S3285 had no proof, and the inclusion in S3304(1) is backwards (S3102(2) has $\mathcal E_4^{\mathrm{cut}}\subseteq\mathcal E_4^{\mathrm{strat}}$), so this conjecture does not reach S3103.

This conjecture is implied by its conclusion: if no decomposition of rank $\le n^{2+\epsilon}$ exists it holds vacuously, so it is equivalent to S0622 at $k=7$ with $\epsilon<\frac13$ (S3643). Its content is the shape of the target: a low-rank decomposition would have to fill the closure with jump cores and $\mathrm{Ov}_5$. By S3569 that cannot be excluded from the supports alone. A proof must charge the fourth piece arithmetically, and must control off-layer points.

## Evidence

Stated in `attacks/round35-repair/succ-0203-note.md`, section 4. No evidence in either direction.

## History

- 2026-10-30 created in round 35 by agent succ-0203, as the hypothesis of S3643, replacing the hypothesis of S3285.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
