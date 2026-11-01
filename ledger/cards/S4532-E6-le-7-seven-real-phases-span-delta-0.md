---
id: S4532
aliases: [S4532]
kind: theorem
title: E(6) <= 7 - seven real quadratic phases on six bits span delta_0, so the tower is not optimal and every exponent below log2(64)/log2(7) fails
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0039, S4460]
assumes: []
concludes: []
related: [S0067, S0068, S0137, S4530, S4485, S4522, S4478]
proofs: [attacks/round23-capture/53-compute-E.md, attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U01.md, attacks/round40-conditioning/referee-U08.md]
superseded_by:
tags: [full-support, gadget, delta-0, round39]
lean:
statement_sha: 8d09aff6b6e47ad9
---

## Statement

On $\mathbb F_2^6$ with coordinates $x_0,\dots,x_5$ let $\omega_j=(-1)^{q_j}$, where $q_1=0$ and

- $q_2=x_0+x_1+x_2+x_3+x_5+x_0x_1+x_0x_3+x_0x_4+x_1x_3+x_1x_4+x_2x_5+x_4x_5$,
- $q_3=x_0+x_2+x_5+x_0x_1+x_0x_2+x_0x_3+x_0x_5+x_1x_2+x_1x_5+x_2x_3+x_2x_5+x_3x_4+x_3x_5$,
- $q_4=x_2+x_5+x_0x_3+x_0x_5+x_1x_4+x_1x_5+x_2x_4+x_3x_4+x_4x_5$,
- $q_5=x_1+x_2+x_3+x_4+x_0x_1+x_0x_2+x_0x_3+x_0x_4+x_1x_3+x_1x_4$,
- $q_6=x_0+x_1+x_3+x_4+x_0x_1+x_0x_3+x_0x_4+x_1x_3+x_1x_4$,
- $q_7=x_4+x_5+x_0x_1+x_1x_2+x_1x_4+x_2x_3+x_2x_4+x_3x_5$.

Then $\frac18(\omega_1+\omega_2+\omega_3+\omega_4+\omega_5+\omega_7)+\frac14\omega_6=\delta_0$. Consequently $E(6)\le7$, $E(6t)\le7^t$, and for every $t\ge1$ the span $V_t$ of the $7^t$ tensor-product phases on $\mathbb F_2^{6t}$ has $K_{V_t}(0)=64^t$, which is $(\dim V_t)^{\log_264/\log_27}$ with $\log_264/\log_27>2.137$.

## Description

The tower gives $E(2t)\le2^t$, and this beats it: exponent $\log_27/6<0.468$ per bit against $\frac12$. So $\mathrm{fs}(|0^n\rangle)\ne2^{\lceil n/2\rceil}$ at $n=6$, no statement of the form $K_V\le s^2$ can hold, and any universal capture exponent is above $2.137$. At $k=5$ the capture route needs exponent below $\frac52$, so it survives with little room. Round 23 found this by search. It sat on the `stated` card S0039 under the name $E(h)$, and round 39, using the name $Q(n)$, missed it. For this basis of seven phases $\lambda_{\min}\approx0.0993$.

## Evidence

Exact check at all 64 points: `attacks/round23-capture/53-compute-E.md`, and rerun by the coordinator in round 39.

## History

- 2026-10-31 created in round 39 by the coordinator, from Theorem 53.1 of `attacks/round23-capture/53-compute-E.md`, after the identity was rechecked exactly at all 64 points.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U01.md`): Correct. All 64 points of the identity recomputed by hand from the sealed $q_j$ here and, through the $\mathbb F_4^3$ form, in `attacks/round40-conditioning/referee-U08.md`. The tensor and $K$ clauses are one line from S4460(e).
