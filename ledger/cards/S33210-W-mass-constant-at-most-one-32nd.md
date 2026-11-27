---
id: S33210
aliases: [S33210]
kind: proposition
title: calibration of W-mass stability - the 5-gadget family has mass (5^H+31)/32, so any eta in WM is at most 1/32
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33000]
assumes: []
concludes: []
related: [S33122, S33037, S33127, S33064, S32869]
proofs: [attacks/round52-first-rungs/22-referee-09.md]
referees: []
superseded_by:
tags: [W-state, structure, stability, calibration]
lean:
statement_sha: 2e00700a07e3a80d
---

## Statement

For $H\ge1$ let $S_H$ and $S'_H$ be the decompositions of $W_{5^H}$ and $W_{5^H+1}$ given by [[S33000]] ($\frac{5^H-1}2$ terms of support dimension $4$ and one point, resp. one line). Then
$$\sum_{t\in S_H}2^{-\dim\operatorname{supp}t}=\frac{5^H+31}{32},\qquad\sum_{t\in S'_H}2^{-\dim\operatorname{supp}t}=\frac{5^H+15}{32}.$$
Consequently, if $\epsilon,\eta>0$ and $m_0$ are such that every finite family $S$ of stabilizer states on $m\ge m_0$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le(\frac12+\epsilon)m$ has $\sum_{t\in S}2^{-\dim\operatorname{supp}t}\ge\eta m$, then $\eta\le\frac1{32}$.

## Description

A calibration of W-mass stability WM ([[S33122]]), whose card records only the $W_4$-blocks (mass $\frac m{16}$). Line 09's $5$-gadget family ([[S33000]]) has $\frac{5^H+1}2$ terms, hence excess at most $\frac12$, and mass $\frac m{32}+O(1)$. So WM can hold only with $\eta\le\frac1{32}$. Through the $\frac\eta{12}$ of [[S33127]], the slope gain WM gives for $\chi(\phi\otimes W_b)$ is then at most $\frac1{384}$, unless that reduction is sharpened. The family satisfies WM for every $\eta\le\frac1{32}$, so WM is not threatened. For the basis-free form WS ([[S33037]]) no such cap follows, because the Lagrangian may be chosen after the family; in the computational basis the family has WS-charge $\frac m{32}+O(1)$.

Proof. $\frac{5^H-1}2\cdot2^{-4}+2^0=\frac{5^H+31}{32}$ and $\frac{5^H-1}2\cdot2^{-4}+2^{-1}=\frac{5^H+15}{32}$. For the consequence: $|S_H|=\frac{5^H+1}2\le(\frac12+\epsilon)5^H$ once $5^H\ge\frac1{2\epsilon}$. So for all large $H$, $\eta\,5^H\le\frac{5^H+31}{32}$, and letting $H\to\infty$ gives $\eta\le\frac1{32}$.

## Evidence

`attacks/round52-first-rungs/22-referee-09.md`, Section 5 (referee of line 09).

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 22.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
