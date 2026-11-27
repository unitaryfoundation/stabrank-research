---
id: S38371
aliases: [S38371]
kind: theorem
title: code trees cannot refute TG' - partitioned code trees for W_m^(x)k with >= 3 registers have >= ceil(m/2)^(log2 5) terms; two-register code trees for Psi x W_m have >= (ceil(m/2) chi(Psi))^(log2(3)/2) terms, a gain >= m^0.17 for chi(Psi) < m^3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0030, S37700, S38222, S38370]
assumes: []
concludes: []
related: [S38190, S38090, S38192, S37385, S0338, S0350]
proofs: [attacks/round58-tower-growth/04-tower-adversary.md]
referees: [attacks/round58-tower-growth/06-referee-04.md]
superseded_by:
tags: [W-state, tower, junk, code, barrier, upper-bound]
lean:
statement_sha: ed61f38b57ce8a17
---

## Statement

Let $f=\lceil m/2\rceil$ and $\theta_2=\frac12\log_23$; code trees are as in [[S38222]] and [[S38370]], with fixed registers.
(a) Every code tree for $W_m^{\otimes k}$ whose registers are $q\ge3$ nonempty unions of the $k$ blocks has at least $f^{\log_25}$ terms.
(b) For every vector $\Psi\ne0$ on qubits disjoint from the block $C$ of $W_m$, every code tree for $\Psi\otimes W_m$ with the two registers $(\mathrm{supp}\,\Psi, C)$ has at least $(f\,\chi(\Psi))^{\theta_2}$ terms; in particular at least $(1+\delta)\chi(\Psi)$ terms whenever $\chi(\Psi)\le\big(f^{\theta_2}/(1+\delta)\big)^{1/(1-\theta_2)}$, and at least $2^{-\theta_2}m^{\theta_2-3(1-\theta_2)}\chi(\Psi)$ terms whenever $\chi(\Psi)<m^3$.
(c) Let $0<\epsilon<\log_25-2$ and $\delta>0$. For all large $m$, if $2\le j$ and $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, then no code tree of type (a) for $W_m^{\otimes(j+1)}$ and no code tree of type (b) with $\Psi=W_m^{\otimes j}$ has fewer than $\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ terms.

## Description

The adversary side of TG$'$ ([[S38190]]) for the only known product-beating mechanism. A violation of TG$'$ at $(\delta,\epsilon)$ needs height $j\ge2$ for large $m$ (by [[S37700]], $\chi(W_m^{\otimes2})\ge m^{6/5-o(1)}$) and a decomposition of $W_m^{\otimes(j+1)}$ with fewer than $\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ terms. Partitioned code trees with $\ge3$ registers stay above $f^{\log_25}=m^{2.32-o(1)}$ ([[S38370]] at $k=3$; $f^{q\log_2\varphi}\ge f^{2.77}$ for $q\ge4$), and the black-box extension (old tower as one register, new block as the other) gains a factor $m^{0.17}$ throughout $\chi<m^3$, and $m^{0.377-0.21\epsilon}$ below $m^{2+\epsilon}$. Since TG$'$ is existential in $\epsilon$, these code trees can never refute it. Per added block, block-register code trees grow by at least $f^{\log_2\varphi}$ in geometric mean: codes over many blocks never push the growth factor toward 1. The cell construction [[S38090]](b) is a two-register code tree and is covered. Calibration (sketch in the file): cell triangles of $W_3$'s give code trees with $\chi(W_m^{\otimes k})\le8(\frac{1+\sqrt3}3)^k(\frac m2)^k$ for $6\mid m$.

Only remaining fixed-partition code trees: two registers $W_m^{\otimes a}\,|\,W_m^{\otimes b}$ with $a,b\ge2$; they have $\ge\chi(W_m^{\otimes2})^{\log_23}$ terms, which exceeds $m^{2+\epsilon}$ once $\chi(W_m^{\otimes2})\ge m^{(2+\epsilon)/\log_23}=m^{1.262+0.631\epsilon}$ (proved: $m^{6/5-o(1)}$, [[S37385]]).

Proof. (a) every register has rank $\ge f$; apply S38370 with $\theta=\frac13\log_25$ ($q=3$) or $\log_2\varphi$ ($q\ge4$). (b) S38370 at $k=2$. (c) type (a): $f^{\log_25}>m^{2+\epsilon}$ for large $m$; type (b): $\chi(W_m^{\otimes j})\le\chi(W_m^{\otimes(j+1)})<m^3$, then (b).

## Evidence

`attacks/round58-tower-growth/04-tower-adversary.md`, Section 1.2 (Corollary B, the uncovered case, calibration).

## History

- 2026-11-23 created in round 58 by line 04 (tower adversary).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
