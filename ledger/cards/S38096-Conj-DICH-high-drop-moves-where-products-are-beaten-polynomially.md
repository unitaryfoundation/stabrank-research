---
id: S38096
aliases: [S38096]
kind: conjecture
title: Conj DICH - at every stage c in [ceil(m/2)+2, m] where chi(W_m x W_m x W_c) <= m^(3-delta), some optimal decomposition has an admissible move of length r with drop at least c0 r m^(1+eps)
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337, S37941]
assumes: []
concludes: []
related: [S37942, S38097, S37940, S37883, S38093, S0622]
proofs: []
referees: []
superseded_by: S38220
tags: [W-state, third-layer, sharing, move, existence-form, dichotomy, open]
lean:
statement_sha: 47d25e26dffdc5a9
---

## Statement

There are $\delta\in(0,1)$, $\epsilon>0$ and $c_0>0$ such that for all large $m$ and every integer $c$ with $\lceil m/2\rceil+2\le c\le m$ and $\chi(W_m\otimes W_m\otimes W_c)\le m^{3-\delta}$, some optimal decomposition $T$ of $W_m\otimes W_m\otimes W_c$, some integer $r$ with $1\le r\le c-\lceil m/2\rceil$ and some admissible move $M$ of length $r$ at $c$ (in the sense of [[S37941]], with $\Phi=W_m\otimes W_m$) satisfy $|T|-\dim\operatorname{span}\{Mt:t\in T\}\ge c_0\,r\,m^{1+\epsilon}$.

## Description

The dichotomy "beating products polynomially forces a high-drop move", in existence form. It is ESM ([[S37942]]) restricted to the stages where the product count $\approx\frac{m^2c}8$ is beaten by a polynomial factor; elsewhere the third layer is already above $m^{3-\delta}$. It gives [[S0622]] at $k=3$ by [[S38097]].

Restatement check. (i) Implied by ESM, and weaker. (ii) Not vacuous under the goal: if $\chi(W_m\otimes W_m\otimes W_c)\approx m^{5/2}$ at every stage, [[S0622]] holds and DICH still asks for a high-drop move in some optimal decomposition at every stage. A threshold $m^{2+\epsilon}$ in place of $m^{3-\delta}$ would make it vacuous under S0622 and fail the check. (iii) Vacuous wherever the stage rank is $\ge m^{3-\delta}$, in particular true under the exact triple product law. (iv) Not touched by the spread and box decompositions [[S37940]], [[S37883]] (they have $\frac{m^3}8$ terms). (v) Untested: every known decomposition of $W_m^{\otimes3}$ beats the product count by at most a constant factor ([[S38090]], [[S38093]]), so none meets the hypothesis; the hypothetical nested-triangle mechanism that would meet it produces tensor products of decompositions with heavily shared third-block factors (file 1.3 readings 3-4), consistent with DICH. A proof must choose the decomposition (as for ESM) and may use the size hypothesis, which by the slice count forces terms of large third-block projection when $\delta$ is close to $1$.

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Section 1.6.

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S38220 (referee).
