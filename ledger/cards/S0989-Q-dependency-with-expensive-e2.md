---
id: S0989
aliases: [S0989]
kind: question
title: Q - is there an F2-dependency of K flats with rho_2 of its second elementary symmetric function superlinear in K?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0820, S0988]
related: [S0985, S0987]
proofs: []
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [question, shadow, division, round29]
statement_sha: fa415b2f6b9c4ed3
---

## Statement

Is there a family of flat multisets $A_1,\dots,A_K$ of $\mathbb F_2^n$ with $\sum_l\mathbf 1_{A_l}\equiv0\pmod2$, $K=n^{\omega(1)}$, and $\rho_2\big(\sum_{l<l'}\mathbf 1_{A_l\cap A_{l'}}\big)\ge K^{1+\delta}$ for a fixed $\delta>0$?

## Description

A yes refutes the linear division lemma $\mathrm{DL}(P)$ of [[S0985]] for every polynomial $P$, via [[S0988]]; it cannot touch the weak form. Structured dependencies tried have small $e_2$: hyperplane families (a quadratic, $\rho_2\le n/2+1$), refinements, two ladders of one quadric (a cubic, $\rho_2=O(n^3)$); but all of these have $K\le\mathrm{poly}(n)$, so they do not test the question. A dependency is two flat representations of one function, so random examples are not available. A heuristic digit count (route file Section 1.3) suggests that a quadratic division lemma is the natural form.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Question 1.8.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 checked by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`). The question is well posed. A yes gives $\chi_R(h/\varpi)\ge\frac12K^{1+\delta}>P(n)K$ once $K^\delta>2P(n)$, which refutes DL($P$) for polynomial $P$; it cannot refute wDL ($\rho_2(e_2)\le K^2$). The two-ladder cubic remark was checked numerically (`scripts/r29_32_e2.py`). `priority: normal` changed to `normal`. Stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
