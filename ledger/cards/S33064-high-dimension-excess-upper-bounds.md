---
id: S33064
aliases: [S33064]
kind: proposition
title: upper bounds on ex_w(m) - ex_0 = 0, ex_1 <= 1, ex_2(4k) = 0, ex_3(5^H) <= 3 and ex_3 = O(log m), ex_w <= (2^ceil((w-3)/2) - 1) m/2 + O(log m)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33060]
assumes: []
concludes: []
related: [S32865, S32869, S33063, S0185, S0403]
proofs: [attacks/round52-first-rungs/11-w-stability-adversary.md]
referees: [attacks/round52-first-rungs/23-referee-11.md]
superseded_by:
tags: [W-state, construction, upper-bound, stability]
lean:
statement_sha: d70b86bf2e256b90
---

## Statement

With $\mathrm{ex}_w$ as in [[S33060]]: $\mathrm{ex}_0(m)=0$ for $m\ge2$; $\mathrm{ex}_1(m)=0$ for $m\equiv0,3\pmod4$, $m\ge3$, and $\mathrm{ex}_1(m)\le1$ for $m\ge5$; $\mathrm{ex}_2(4k)=0$; $\mathrm{ex}_3(5^H)\le3$ for $H\ge1$ and $\mathrm{ex}_3(m)=O(\log m)$; and for $w\ge4$, $\mathrm{ex}_w(m)\le(2^{\lceil(w-3)/2\rceil}-1)\frac m2+O_w(\log m)$.

## Description

Blocks: pairs (dim 1), the $W_3$ sieve pair $\frac12(1+(-1)^{e_2})\mathbf 1_{O_3}$ (dim 2), the $W_4$ block of `main.tex` Example W4 (dim 3), and line 09's (G5) recursion: $\frac12(1+(-1)^{e_2})\mathbf 1_{O_5}=\mathbf 1_{E_5}+\delta_{\mathbf 1_5}$, recursed on the exported points (line 09 Theorem B), gives $\frac{5^H-1}2$ terms of dimension $4$ and one point on $5^H$ qubits; the point is lifted quadratically ([[S33060]]). Higher $w$: lift the dimension-$4$ terms quadratically. Consequences: [[S32865]], [[S32869]] and [[S33063]] are false with $w\le3$; if S32869 holds with threshold $w$, its constant $c$ in [[S33061]](2) is at most $\frac12(2^{\lceil(w-3)/2\rceil}-1)$.

## Evidence

`attacks/round52-first-rungs/11-w-stability-adversary.md` Section 1.4; `attacks/round52-first-rungs/09-w-stability-proof.md` Sections 1.1, 1.2 (gadgets, unrefereed there, rechecked in line 11).

## History

- 2026-11-21 created in round 52 (wave 2) by line 11.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/23-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
