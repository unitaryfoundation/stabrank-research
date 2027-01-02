---
id: S47980
aliases: [S47980]
kind: theorem
title: "Splitting first words among 44 pairs gives exact T exponent below 0.394580563"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S47973, S47979]
assumes: []
concludes: []
related: [S47971, S47972]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, upper-bound, exponent, cat-state]
statement_sha: ccfa4d01c5e7f75c
---

## Statement

With $q=13153747/10^7$, write
$$
 B=62100497942464676189443+1540529742949037530176q-2158669261\cdot3^{48}/10^{12}.
$$
Then $c_T\le\log_2(B)/192=0.39458056290085\ldots <0.394580563$.

## Description

Use [[S47973]] with the control price from [[S47979]]. Split each first label into groups of words, leaving any unused words in the original expansion. Pair whole groups, with the additional option of preparing some residual terms outside the paired alternatives. The joint expansion remains valid after zeroing those terms in both the residual and the modified directions.

## Evidence

Section 17. The verifier checks 44 pairs on 46 labels. Counts are integral and disjoint at the word level. It recomputes all prices with rational arithmetic, rounds the 44 savings down separately and checks the logarithm using a series with an explicit remainder.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
