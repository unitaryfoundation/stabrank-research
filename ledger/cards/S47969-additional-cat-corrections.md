---
id: S47969
aliases: [S47969]
kind: theorem
title: "Thirty additional corrections give an exact T upper exponent below 0.394951"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S47968]
assumes: []
concludes: []
related: [S0006, S47967]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: 40e492e56687dfe9
---

## Statement

The exact stabilizer rank of the 98-qubit magic cat is at most $259196178864$. Thus $c_T\le\log_2(259196178864)/96=0.39495055722461\ldots<0.394951$.

## Description

Each of 30 extra corrections restricts the construction of [[S47968]] to words with six prescribed GHZ letters. The other 18 sites still alternate. A restricted correction costs 39,088,169 stabilizers. The exact overlap count gives 1,412,780,512 more cancellations than [[S47968]], for a net saving of 240,135,442 terms.

## Evidence

Section 10 of the proof gives all 30 sets. The verifier checks the signs at the remaining sites, counts every overlap by subset enumeration and compares integer powers for the exponent.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
