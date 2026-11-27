---
id: S39902
aliases: [S39902]
kind: conjecture
title: Conj GAIN_infinity - the gain G(m) = fs(W_m)/Q(m-1) tends to infinity; equivalently the ball ratio rho(n) tends to infinity
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0004, S39900]
assumes: []
concludes: []
related: [S39901, S39903, S39904, S39906, S39907, S39908, S39909, S39526, S39601]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, gain, ball, open, round61]
lean:
statement_sha: 7776400cbc6293ba
---

## Statement

$G(m)\to\infty$ as $m\to\infty$ (notation of S39900).

## Description

The weakest statement that separates $W_m$ from a point asymptotically. Since $\frac12\rho(m-1)\le G(m)\le2\rho(m-1)$ (S39906), it is equivalent to $\rho(n)\to\infty$: the radius-1 ball on $n$ bits costs unboundedly more than the point on $n-1$ bits. It follows from GAIN$_\eta$ (S39904).

What it gives: $\mathrm{fs}(W_m)\ge G(m)(m-1)^2/(288\log_2m+144)$ (S2303(3)), so $\mathrm{fs}(W_m)=\omega(m^2/\log m)$; with $G(m)\ge K\log_2m$ eventually, $\mathrm{fs}(W_m)\ge(K/288-o(1))m^2$. It does not give FSW (S39600), and no known reduction uses a sub-polynomial gain.

Restatement check.
- Not implied by any card read: known are $1\le\rho(n)\le\min\{2(\lfloor\frac{n+1}2\rfloor+2),\,2^{\lfloor n/2\rfloor}/Q(n-1)\}$ and $\rho(n)=1$ for $n\le5$ (S39907).
- Not refuted: nothing gives $\rho=O(1)$ for $n\ge6$. A yes answer to Question BALL (S39909) would refute it.
- S4484 puts no constraint on it (S39908). It is not a statement about $Q$'s growth, so it is not AND or FSW in disguise. It is the weakest "no" to S39526 at $J=1$.
- Calibration (S39908): a proof must read the ball's complement at weights $\ge4$ with weight $\equiv0,1$ mod 4.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.1, §1.2(d), §2.

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
