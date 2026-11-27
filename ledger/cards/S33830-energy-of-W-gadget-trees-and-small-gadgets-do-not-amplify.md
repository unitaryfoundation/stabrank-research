---
id: S33830
aliases: [S33830]
kind: theorem
title: energy of W-gadget trees - the l2 mass of the S33001 decompositions tends to e_G/(a-b), blows up for weighted gadgets with b rho^2 >= a, and is at least 2^(D+1)/(D+1)^2; gadgets with at most two terms do not amplify
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33001, S33531]
assumes: []
concludes: []
related: [S33537, S33831, S33832, S33004, S33504, S33680]
proofs: [attacks/round52-first-rungs/40-coefficient-bound-W.md]
referees: [attacks/round52-first-rungs/45-referee-40.md]
superseded_by:
tags: [W-state, stability, gadget, NORM-BASED]
lean:
statement_sha: 34670b0b36cc9ff3
---

## Statement

Call a set $G$ of $s=\frac{a-b}2$ stabilizer states on $a$ qubits a weighted $(a,b)$-gadget of ratio $\rho>0$ if there are $b$ linearly independent $p\in\mathbb F_2^a\setminus E_a$ and $\varepsilon_p\in\{\pm1,\pm i\}$ with $g=\mathbf 1_{E_a}+\rho\sum_p\varepsilon_p\delta_p\in\operatorname{span}G$ ($\rho=1$: the gadgets of [[S33001]]). Let $e_G=\sum_{t\in G}|c_t|^2|A_t|$ for the (unique) representation $g=\sum c_tt$, $t$ unimodular on its support $A_t$, and $D=\min_{t\in G}\dim A_t$. Then for every $H\ge1$ the recursion of [[S33001]] gives optimal decompositions $S_H$ of $W_{a^H}$ whose normalized coefficients satisfy
$$\|\hat c\|_2^2=a^{-H}\Bigl(e_G\sum_{h=1}^Hb^{h-1}a^{H-h}\rho^{2(h-1)}+(b\rho^2)^H\Bigr).$$
Hence: (a) if $\rho=1$, $\|\hat c\|_2^2\to e_G/(a-b)$; (b) if $b\rho^2\ge a$, $\|\hat c\|_2^2\to\infty$; (c) if $\rho=1$ and $D\ge2$, $e_G\ge(a-b)2^{D+1}/(D+1)^2$; (d) if $b\ge1$ and either $s=1$, or $s=2$ with both terms on one support, then $\rho=1$; if $s=2$, $\rho\ne1$ and the supports differ, a term whose support is not contained in the other's has dimension at most $2$.

## Description

Section 1.2 of the route file (Proposition 1, Lemma 3). The tree copies of $G$ at level $h$ are Clifford images (CNOT circuits and phase gates, which keep support sizes) scaled by $\rho^{h-1}$, so energies add exactly; optimality makes the representation unique. (c) is [[S33531]](i) on $S_H$ in the limit. (d): constant modulus on supports, plus the facts that a flat inside $E_a\cup P$ has dimension $\le3$, a flat inside $E_a$ or inside $P$ has at most two points, and two equal-support terms combine as $c\,u(1+i^{r})$ with odd $r$ on an affine hyperplane or nowhere. Calibration: the 5-gadget ($e_G=8$, limit $2$), $\mathbf 1_{O_3}$ as a $(3,1,2)$-gadget (limit $2$), the $W_4$-block (limit $1$). Use: (b) is the only tree mechanism that makes coefficients unbounded while all terms stay low-dimensional, so an amplifier would refute [[S33537]] without touching [[S33230]]; see [[S33832]].

## Evidence

`attacks/round52-first-rungs/40-coefficient-bound-W.md`, Section 1.2.

## History

- 2026-11-22 created in round 52 (wave 4) by line 40.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/45-referee-40.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
