---
id: S47995
aliases: [S47995]
kind: lemma
title: "A linear inequality for a pair of exact stabilizer rank decompositions"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47994]
assumes: []
concludes: []
related: [S47988]
proofs: [attacks/auto-S47962-cat-contraction/PRICES.md, attacks/auto-S47962-cat-contraction/verify_pool.py, attacks/auto-S47962-cat-contraction/pool.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound]
statement_sha: c04ca004dd14b194
---

## Statement

For an admissible function $p$ and states with estimates $a_i\ge p(V_i)$ let $d_i=a_i-p(V_i)$. If omissions leave estimates $a,b$ in two states $i,j$ as in PRICES.md and the product of the reduced states costs $J$ including child terms with multiplicities $n_k$, then $b d_i+a d_j-\sum_k n_k d_k\ge ab-J$.

## Description

The saving for a reduced state cannot exceed the saving on the full state, since the omitted literals recover it. Multiply the two estimates with their actual savings and discard the product of those savings. Upper-bound the product by the expansion with child savings credited.

## Evidence

Section 2 of PRICES.md, which also bounds the effect of rounding the multipliers used to add inequalities.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
