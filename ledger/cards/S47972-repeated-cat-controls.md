---
id: S47972
aliases: [S47972]
kind: theorem
title: "Charging repeated one-qubit controls gives exact T exponent strictly below 0.3946"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S0330, S0362, S47968, S47969, S47971]
assumes: []
concludes: []
related: [S0006, S47970]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank, symmetric]
statement_sha: c5e0d53434cfc7b2
---

## Statement

Write $\gamma=3^{1/4}$. The exact exponent for powers of T satisfies $c_T\le\log_2(62092830844559293555843+1540529742949037530176\gamma)/192=0.3945999940526\ldots<0.3946$.

## Description

Use two blocks of lengths 23 and 25 in the coupled construction of [[S47971]]. Each correction can use a general phase on the control. Group identical single-qubit inputs across copies and bound their joint rank by [[S0362]]. A fixed number of types incurs just a constant prefactor. The weighted cost in the logarithm is for the asymptotic exponent. For a single 194-qubit cat use [[S47971]].

## Evidence

Section 13. The verifier counts cancellations on 90 by 98 labels and counts every set of positions carrying the GHZ letter in both blocks, checking the overlaps between both directions of conditional adjustments. The strict exponent is certified with $q=13160741/10^7>3^{1/4}$ and an integer power inequality.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
