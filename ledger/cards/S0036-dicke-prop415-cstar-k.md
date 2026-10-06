---
id: S0036
aliases: [S0036]
kind: proposition
title: Dicke draft Prop 4.15, c*_k <= 2 / C(k+3,3)
status: deprecated
date: 2026-09-13
round: writeup/dicke
uses: [S0001, S0004, S0034]
proofs: [writeup/dicke/main.tex]
superseded_by: S0312
tags: [Dicke, upper-bound]
statement_sha: 1f8e2bc3b6c54bda
---

## Statement

With $c^\ast_k:=\limsup_n\chi(D^n_k)/\binom nk$ (convention of `writeup/dicke/main.tex`), for every $k\ge1$: $c^\ast_k\le2/\binom{k+3}{3}$.

## Description

Tiling argument of the Dicke draft. Its proof uses the refuted [[S0034]], so it is unproved for $k\ge4$ (the 2026-09-14 review). The ledger therefore marks it tainted although the draft labels it a proposition; for $k\le3$ it may survive via [[S0035]]. Action: deprecate and re-state with the correct range, or repair.

## Evidence

`writeup/dicke/main.tex` (Prop 4.15).

## History

- 2026-10-02 card created (seed) with the draft's own status, to show the taint.
- 2026-10-03 deprecated, superseded by [[S0312]]. The draft's proof rests on the refuted [[S0034]]; the bound itself is true and weaker than what the series proves without S0034. For $k\le6$ the values in S0312 are below $2/\binom{k+3}3$ ($1/2$, $3/16$, $1/12$, $9/256$, $1/64$, $27/4096$ against $1/2$, $1/5$, $1/10$, $2/35$, $1/28$, $1/42$). For $k\ge7$ the product inequality of [[S0310]] applied to the $k=2$ and $k=3$ values of S0312 gives $c^*_k\le(3/16)^{k/2}$ for even $k$ and $(1/12)(3/16)^{(k-3)/2}$ for odd $k$, below $2/\binom{k+3}3$ by induction in steps of two, since $(k+1)(k+2)/((k+4)(k+5))\ge2/7>3/16$. The $\limsup$ of the draft equals the limit by [[S0309]].
