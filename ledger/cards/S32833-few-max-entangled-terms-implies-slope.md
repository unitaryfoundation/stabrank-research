---
id: S32833
aliases: [S32833]
kind: theorem
title: reduction - a bound |T_max| <= (1/2 - eps) b on optimal decompositions of psi_{a,b} gives lambda(a) >= 1/2 + eps/(a-1+K_a)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S32830, S0326, S0320, S0350]
assumes: [S32831]
concludes: [S32832]
related: [S0367, S0368, S32834]
proofs: [attacks/round52-first-rungs/02-fixed-a-slope.md]
referees: [attacks/round52-first-rungs/05-referee-02.md]
superseded_by:
tags: [W-state, lower-bound, reduction]
lean:
statement_sha: 7c2fb1a497434d3b
---

## Statement

Let $a\ge3$, $K_a=(2^{a-1}-1)2^a$, and suppose $\varepsilon>0$ and $b_0$ are such that every optimal decomposition $T$ of $\psi_{a,b}$ with $b\ge b_0$ has $|T_{\max}|\le(\frac12-\varepsilon)b$ ($T_{\max}$ as in [[S32830]]). Then $\gamma(a,b)\ge(\frac12+\frac{\varepsilon}{a-1+K_a})\,b$ for all $b\ge b_0$, hence $\lambda(a)\ge\frac12+\frac{\varepsilon}{a-1+K_a}$ and $\liminf_n\chi(D^n_2)/n\ge\frac12+\frac{\varepsilon}{a-1+K_a}$. At $a=3$ the constant is $\frac{\varepsilon}{26}$.

## Description

Corollary 4 of `02-fixed-a-slope.md`. Optimal decompositions lie in $\mathcal D(a,b)$ ([[S0326]]); [[S32830]] with $|T_{\max}|\le\lceil b/2\rceil-\varepsilon b$ gives the bound on $\gamma(a,b)$; the limit is [[S0350]] and the Dicke consequence is $\chi(D^n_2)\ge\gamma(a,n-a)$ ([[S0320]]). The $a=3$ analogue through [[S0367]] and [[S0368]] has constant $\frac{2\varepsilon}{49}$ and a stronger hypothesis.

## Evidence

`attacks/round52-first-rungs/02-fixed-a-slope.md` (Corollary 4).

## History

- 2026-11-21 created in round 52 by line 02; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/05-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
