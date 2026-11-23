---
id: S39066
aliases: [S39066]
kind: theorem
title: AT3 (S39065) implies TG' (S38190), hence S0023
status: refereed
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S39060, S39063, S37700]
assumes: [S39065]
concludes: [S38190]
related: [S38191, S0023, S38192, S38296]
proofs: [attacks/round59-bk-star/12-large-m-scalars.md]
referees: [attacks/round59-bk-star/15-referee-12.md]
superseded_by:
tags: [reduction, amplitude-accounting, W-tower, norm-based]
lean:
statement_sha: df80d90169a45561
---

## Statement

If Conjecture AT$_3$ ([[S39065]]) holds, then Conjecture TG$'$ ([[S38190]]) holds.

## Description

Proof.
- Under AT$_3$ with constant $C<\frac12$, the frame bound S39063(a) and $F(W_m^{\otimes3})=(\frac9{4m})^3$ (S39060) give
$$\chi_3\ \ge\ \lambda_{\min}(G_T)/F(W_m^{\otimes3})\ \ge\ \chi_3^{-C}\Big(\frac{4m}9\Big)^3,\qquad\text{so}\qquad\chi_3\ge\Big(\frac{4m}9\Big)^{3/(1+C)} .$$
- Fix $\epsilon\in(0,1]$ with $\epsilon<\frac3{1+C}-2$. Then $\chi_3\ge m^{2+\epsilon}$ for all large $m$.
- For $j\ge2$: $\chi_{j+1}\ge\chi_3\ge m^{2+\epsilon}$, since $j\mapsto\chi_j$ is nondecreasing (contract one block with $\langle e_1|$).
- For $j=1$: $\chi_1=\lceil m/2\rceil$ lies below $m^{4/3}2^{-C'\sqrt{\log m}}$ for large $m$, so [[S37700]] gives $\chi_2\ge(1+\delta)\chi_1$. Round 58 Theorem 1.6 (S38296) at $\ell=1$ gives this with factor 2.
- Hence TG$'$ holds with $\delta=1$, this $\epsilon$, and $m_0$ large. [[S38191]] then gives [[S0023]].

The reduction passes through the height-three bound $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$. That bound is itself sufficient (the route of S38192), so AT$_3$ is a strengthening of a known sufficient statement, not a weakening.

## Evidence

`attacks/round59-bk-star/12-large-m-scalars.md` §2 (Reduction).

## History

- 2026-11-23 created in round 59 (wave 2, line 12).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/15-referee-12.md (fixes listed there).
