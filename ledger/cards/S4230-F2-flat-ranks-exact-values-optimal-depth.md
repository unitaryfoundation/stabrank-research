---
id: S4230
aliases: [S4230]
kind: computation
title: F2 flat ranks: rho_2(delta_{n,2}) = 2, 2, 3, 4 (n = 3..6), in {6,7} at n = 7; rho_2(delta_{n,3}) = 3, 3, 5 (n = 5..7); kappa = 4 at (3,3), (3,4), (4,4); rho_2 > chi at five cells, so optimal decompositions there are not pi-integral
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0004, S0371, S4171]
assumes: []
concludes: []
related: [S0342, S0060, S0341, S4200, S0761, S0762, S0766]
proofs: [writeup/series/08c_obstructions_f2_flat_rank.tex, writeup/series/08b_obstructions_analytic.tex, attacks/round36-referee/referee-N49.md]
referees: [attacks/round36-referee/referee-N114.md]
superseded_by:
tags: [Dicke, obstruction, F2, computation, successor, round36]
lean:
statement_sha: 0f0cf147b04e0cfd
---

## Statement

Let $\delta_{n,k}=\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$, let $\rho_2(f)$ be the least number of flat indicators summing to $f$ over $\mathbb F_2$, and $\kappa(a,b)=\rho_2(\delta_{a,1}\otimes\delta_{b,1})$. Then $\rho_2(\delta_{n,2})=2,2,3,4$ for $n=3,4,5,6$ and $\rho_2(\delta_{7,2})\in\{6,7\}$; $\rho_2(\delta_{n,3})=3,3,5$ for $n=5,6,7$; $\kappa(2,2)=1$, $\kappa(2,3)=2$, $\kappa(3,3)=\kappa(3,4)=\kappa(4,4)=4$. Consequently $\rho_2(\delta_{n,k})>\chi(D^n_k)$ at $(5,2)$, $(6,2)$, $(5,3)$, $(6,3)$, $(7,3)$, where $(\rho_2,\chi)=(3,2),(4,3),(3,2),(3,2),(5,3)$. So at these cells every optimal decomposition $\delta_{n,k}=\sum_{i\le r}c_is_i$, that is one with $r=\chi(D^n_k)$ and $s_i$ stabilizer states with entries in $\{0\}\cup\mu_4$, has all $c_i\in\mathbb Q(i)$ and some $c_i$ of negative $\pi$-adic valuation, $\pi=1+i$: minimality does not force $\pi$-integrality.

## Description

Successor of [[S0342]], which is Wrong in `attacks/round36-referee/referee-N49.md`.

What was wrong. S0342 said "every minimal decomposition" at the five cells. Note 8c takes "minimal" from Note 0: no proper subset of the terms spans the target. The ten point masses of $\delta_{5,2}$ are minimal in that sense, with every coefficient $1$, and the same happens at the other four cells. The proof compares $\rho_2$ with $\chi$, so it covers only $r=\chi$.

What changed. "Minimal" becomes "optimal" in that one clause, and $\delta_{n,k}$ and the normal form of the $s_i$ are spelled out. Every value and the table of $(\rho_2,\chi)$ are unchanged. "Minimality does not force $\pi$-integrality" stays: it is an existence claim, and an optimal decomposition is minimal. [[S4200]] seals the same clause as depth $\ge2$, but it takes the values from this card, so the step is proved here.

Proof of the last clause, inline because S4200 cannot be cited. An optimal decomposition has independent terms, or a shorter one exists, so the $c_i$ are unique and lie in $\mathbb Q(i)$ by Cramer. Suppose all $v_\pi(c_i)\ge0$. Every unit $\pm1,\pm i$ is $1$ modulo $\pi$, so $s_i\equiv\mathbf 1_{A_i}$ pointwise, and reducing the identity modulo $\pi$ writes $\delta_{n,k}$ as a sum of at most $r$ flat indicators. Thus $\chi=r\ge\rho_2>\chi$. This is Note 8b, Lemma 1 and Proposition 2.

Values. Upper bounds are the witness lists of Note 8c, Theorem 5. Lower bounds there are SAT results; referee N49 rederived every one by hand from the moment maps $M_1,M_2$, weight, polar rank and Arf, including $\rho_2(\delta_{7,2})\ge6$, which uses [[S4171]](1). $\kappa(3,4)=\kappa(4,4)=4$ follow from $\kappa(3,3)\ge4$ by monotonicity and the product bound. The values of $\chi$ are [[S0371]]; $(5,3)$ is the $X^{\otimes n}$ image of $(5,2)$, for both $\rho_2$ and $\chi$.

The open value is settled: $\rho_2(\delta_{7,2})=7$ ([[S0766]]). Note 8c, Theorems 2 and 3 and Proposition 4 are structure results kept in the old card's Description.

## Evidence

- `writeup/series/08c_obstructions_f2_flat_rank.tex`: Theorem `thm:values` and Table `tab:values`. Its Theorem `thm:integral`, item 2, still says "minimal"; read it as optimal.
- `writeup/series/08b_obstructions_analytic.tex`: Lemma `lem:coeff`, Proposition `prop:pi`.
- `attacks/round36-referee/referee-N49.md`: the note on S0342, with the counterexample and the hand proofs.
- SAT scripts as in S0342, not needed for the hand proofs: `attacks/dicke-program/proofs/f2_flatrank_sat.py`.

## History

- 2026-10-31 created in round 36 by agent Y7 as the successor of [[S0342]] (`attacks/round36-referee/Y7-report.md`).
- 2026-10-31 Successor of S0342: minimal becomes optimal in the last clause, every value unchanged, depth step proved inline; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N114.md`): Correct. Every value rederived by hand (moments, weight, top forms, polar rank, Arf), no SAT. The optimal-decomposition clause follows from Cramer and reduction mod $\pi$. Exact $\chi$ values are S0371, in `uses`. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
