---
id: S48001
aliases: [S48001]
kind: proposition
title: "Two independent phase projections give exact T exponent below 0.394557121154"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47997, S47993, S47991, S47994]
assumes: []
concludes: []
related: [S47999, S48000, S47998]
proofs: [attacks/auto-S47962-cat-contraction/OPEN.md, attacks/auto-S47962-cat-contraction/verify_open.py, attacks/auto-S47962-cat-contraction/open.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/quadratic.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 6e08cdeaf038381d
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394557121154$.

## Description

Apply a separate phase projection to each of $C_{94}$ and $C_{102}$. On the long correction both projected bits are fixed on $P_{22}P_{24}$ branches. Their combined relative phase is Clifford. This leaves a net charge of at most $P_{22}P_{24}/r^2$ for dropping the join, with $r=1.314539$ in the case $2^{c_T}\ge r$. On each shorter path a fixed bit can be absorbed into its existing general control. Evaluate [[S47997]] with these costs and keep the two separate mask families of [[S47993]].

## Evidence

OPEN.md gives the two projections and the final rational cost. The verifier uses 797 product identities, 165 auxiliary tests and one final inequality. The multipliers are in open.json.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
