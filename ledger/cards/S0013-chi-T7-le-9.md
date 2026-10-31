---
id: S0013
aliases: [S0013]
kind: theorem
title: chi(T^7) <= 9
status: refereed
date: 2026-09-17
round: attacks/round11-fibre-sa
uses: [S0001, S0005, S0014]
proofs: [attacks/round11-fibre-sa/n7/T7_rank9_exact.json, attacks/round11-fibre-sa/n7/pair_recursion.py, writeup/tclass/note.tex]
tags: [T-state, upper-bound, exact-values]
referees: [attacks/round36-referee/referee-N46.md]
statement_sha: d7ff19f725eb78f8
---

## Statement

$\chi(T^{\otimes7})\le9$.

## Description

Two independent proofs. (1) Recursion: [[S0014]] with $n=3$ and $\chi(T^{\otimes3})=3$ ([[S0005]]) gives $3\cdot3=9$, termwise symmetry order 480. (2) Search: the fibre annealer through the $ZZ$ pair slice $A=\varphi\otimes T^{\otimes5}$ found 7 rank-9 hits, 3 verified in exact arithmetic over $\mathbb Q(\omega)$; $S_4\times S_3$-invariant, order 288, inequivalent to (1). Published bound was 12 (QPG Table 1). Note $9<12=2\chi(\mathrm{cat}_7)$, so neither the product bound nor the cat construction is tight at $n=7$.

## Evidence

Exact forms `attacks/round11-fibre-sa/n7/T7_rank9_exact.json`, `n7/T7_rank9_recursion.npy`; verifier `n7/verify_exact.py`; Theorem thm:T7 in `writeup/tclass/note.tex`.

## History

- 2026-10-02 card created (seed).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N46.md`): Correct. S0014 at $n=3$ with $\chi(T^{\otimes3})\le3$ (S0005) gives $9$. Glue identity and cat$_6$ expansion rechecked by hand on all weights. |
