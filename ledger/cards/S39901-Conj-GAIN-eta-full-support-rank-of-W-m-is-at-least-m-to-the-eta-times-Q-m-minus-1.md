---
id: S39901
aliases: [S39901]
kind: conjecture
title: Conj GAIN_eta - fs(W_m) >= m^eta Q(m-1) for all large m, some eta > 0 (polynomial gain of W_m over a point)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0004, S39900]
assumes: []
concludes: []
related: [S39600, S39601, S39526, S39902, S39903, S39904, S39905, S39906, S39907, S39908, S39909, S39752, S39753, S4484]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, gain, uncertainty-principle, open, round61]
lean:
statement_sha: 9e32f4ae647e25f4
---

## Statement

There is $\eta>0$ such that $G(m)=\mathrm{fs}(W_m)/Q(m-1)\ge m^\eta$ for all large $m$ (notation of S39900).

## Description

The polynomial gain asked for by round 60 (referee 11, §2.4). It implies LGAIN (S39903) and GAIN$_\infty$ (S39902) by S39904, and FSW$_\epsilon$ (S39600) for every $\epsilon<\eta$ by S39905: $\mathrm{fs}(W_m)\ge m^{2+\eta}/(288\log_2m+O(1))$. With S39751$_a$, $a<\eta$, it gives TG$'$ (S39752).

Equivalent ball form (S39906): GAIN$_\eta$ implies $\rho(n)\ge n^\eta/2$ for large $n$, and $\rho(n)\ge n^\eta$ for large $n$ implies GAIN$_{\eta'}$ for every $\eta'<\eta$. So it asks the radius-1 ball on $n$ bits to cost polynomially more than the point on $n-1$ bits.

Restatement check.
- It is the "no" answer to Question EMB (S39526) at $J=1$, in polynomial form, since $\frac12\rho_1\le G\le2\rho_1$ (round 60 referee 11 added no card for it). The coordinator may merge.
- Range: false for $\eta>1$ ($G(m)\le\lfloor m/2\rfloor+2$, S39601(a)). S4484 at $k=1$ puts no constraint on $\eta\le1$ (S39908).
- Not implied by AND$_{2+\epsilon}$: if $Q(n)=n^{A+o(1)}$, GAIN is exactly FSW above exponent $A$ (S39905). Not implied by FSW. Not a growth or stall statement, and not base-uniform.
- Calibration (S39908): a proof must read $W_m$ at weights $\ge5$ (the heavy part $h_m$ carries the whole gain), must not use only symmetric phases, and must allow pairwise sharing between units.
- Small values (S39907): $G(2),G(3),G(4)=1,2,1$; $\rho(n)=1$ for $n\le5$. They are no evidence either way.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.1, §2.

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
