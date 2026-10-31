---
id: S0352
aliases: [S0352]
kind: theorem
title: c*_k > 0 for some fixed k >= 3 gives chi(T^m) = Omega(m^k), hence the goal
status: refereed
priority: normal
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0303, S0309]
assumes: [S0351]
concludes: [S0023]
related: [S0045, S0354]
proofs: [writeup/series/06d_layer_constants.tex, writeup/series/01_transfer.tex]
referees: [attacks/round37-referee/referee-R24.md]
superseded_by:
tags: [Dicke, layer-constant, transfer, T-state, reduction]
statement_sha: b9907f95448919c5
---

## Statement

If $c^*_k>0$ for some fixed $k\ge3$, then $\chi(T^{\otimes m})=\Omega(m^k)$. In particular $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for every $\epsilon<1$ and all large $m$, which is the exact form of [[S0023]].

## Description

Reduction card; the hypothesis recorded in `assumes` is the case $k=3$ ([[S0351]]). Proof: $\chi(D^n_k)\ge c^*_k\binom nk$ for every $n\ge k$ ([[S0309]]), so $\chi(D^n_k)=\Omega(n^k)$ at the fixed layer $k$; the polynomial transfer [[S0303]] with $\alpha=k$ gives $\chi(T^{\otimes m})=\Omega(m^k)$ with no log loss. Stated without proof in Note 6d, Problem 4 (a proof of $c^*_k>0$ for any $k\ge3$ would be a superquadratic bound at that layer, which transfers by Note 1). At $k=2$ the same argument gives only $\Omega(m^2)$, which is not the goal.

## Evidence

`writeup/series/06d_layer_constants.tex` (Theorem 1, Problem 4), `writeup/series/01_transfer.tex` (Corollary 2, item 1).

## History

- 2026-10-03 card created; two-line combination of S0309 and S0303.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R24.md`): Correct. $\chi(D^n_k)\ge c^*_k\binom nk$ by definition (S0301, S0309); Note 1 Cor 2 item 1 (S0303) with $\alpha=k$ gives $\Omega(m^k)$; $k\ge3$ gives the $\epsilon<1$ clause. Note 1 gadget and adders rechecked. |
