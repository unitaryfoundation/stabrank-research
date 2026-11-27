---
id: S35546
aliases: [S35546]
kind: question
title: Q (JP3) - is the triple tensor power of the indicator of the weights 5, 9, 13, ... of superlinear stabilizer rank?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001]
assumes: []
concludes: []
related: [S34138, S35540, S35541, S35548]
proofs: []
referees: []
superseded_by:
tags: [W-state, product, junk, open, third-layer]
lean:
statement_sha: 476e2c53d1e18343
---

## Statement

Let $E^{(1)}_m=\{x\in\mathbb F_2^m:|x|\equiv1\pmod4,\ |x|\ge5\}$. Is there $\epsilon>0$ with $\chi\big(\mathbf 1_{E^{(1)}_m}\otimes\mathbf 1_{E^{(1)}_m}\otimes\mathbf 1_{E^{(1)}_m}\big)\ge m^{1+\epsilon}$ for all large $m$?

## Description

Each factor has rank $\lceil m/2\rceil\pm2$ (the mod-4 barrier at one block). By S35540, $\chi(W_m^{\otimes3})$ and $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes3})$ differ by at most $6\gamma(m,m)+12m+44$. So JP3 implies S34138 (S35541), and if $\gamma(m,m)=\chi(W_m\otimes W_m)$ is near-linear (the regime in which S34138 is open) JP3 is equivalent to S34138. The vector is supported on the strings whose three block weights all lie in $\{5,9,13,\dots\}$, a set that no link or codegree link of $W_m^{\otimes3}$ sees. The two-block analogue JP2, $\chi(\mathbf 1_{E^{(1)}_m}^{\otimes2})\ge m^{1+\epsilon}$, is equivalent to superlinear $\gamma(m,m)$.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Section 1.2 and Section 2.

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
