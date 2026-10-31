---
id: S0059
aliases: [S0059]
kind: proposition
title: "Lambda+ (straightening) route is Bravyi-Gosset-hard, even target-relative"
status: deprecated
priority: normal
date: 2026-09-29
round: attacks/round24-k5
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S2300, S2301]
proofs: [attacks/round24-k5/05-straighten.md]
referees: []
superseded_by: S4318
tags: [barrier, Dicke]
lean:
statement_sha: faccba1d9e56d346
---

## Statement

(05 Prop 1.2) Even target-relative straightening $\Lambda^+(r)\ge r^{-\beta}$ is Bravyi–Gosset-hard: for $\phi_\epsilon=(D^n_5+\epsilon|1^6\rangle|T\rangle^{\otimes m})/\mathrm{norm}$ the off-layer block keeps extent $\ge\epsilon^22^{0.2285m}/2$ via the witness $|1^6\rangle\otimes y_0$. (Prop 1.3) With a dimension cap the statement is goal-equivalent.

## Description

Coordinator-verified; retires the $\Lambda^+$ route of the Dicke draft entirely (it was already excluded for $k\le4$ by $\beta^\ast\ge1.046$). Only layer-weighted quantities ($\mu^+$, the weighted restricted spectral frame Thm 3.1, Cor 3.3) escape; those lead to the WHC [[S0066]]. Byproduct Lemma 2.1: two non-orthogonal stabilizer states span a third stabilizer ray iff the overlap is $2^{-1/2}$ or $1/2$.

## Evidence

`attacks/round24-k5/REPORT.md` (Route 05 hand-back).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R22.md`): Minor. Props 1.2, 1.3 rederived. Exact exponent is $\log_2(4-2\sqrt2)=0.22845$, so the literal $0.2285$ fails for $m\gtrsim2\cdot10^4$. Also needs $\epsilon\le1$. One-line repair; see note. |
- 2026-10-31 Sealed decimal $0.2285$ fails for $m\gtrsim2\cdot10^4$; exact exponent $\log_2(4-2\sqrt2)=0.22845$ (referee R22). S4318 uses $\xi(T)^m$; see attacks/round37-referee/Y15-report.md.
