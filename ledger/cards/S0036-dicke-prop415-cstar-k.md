---
id: S0036
aliases: [S0036]
kind: proposition
title: Dicke draft Prop 4.15, c*_k <= 2 / C(k+3,3)
status: proved
date: 2026-09-13
round: writeup/dicke
uses: [S0001, S0004, S0034]
proofs: [writeup/dicke/main.tex]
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
