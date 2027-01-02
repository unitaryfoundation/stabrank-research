---
id: S47971
aliases: [S47971]
kind: theorem
title: "Coupling two blocks of 24 sites gives exact T upper exponent below 0.3946513"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S47967, S47968]
assumes: []
concludes: []
related: [S0006, S47970]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: e8efcc0f8780d1da
---

## Statement

The 194-qubit magic cat has exact stabilizer rank at most $R=64559542556453036356356$. Hence $c_T\le\log_2(R)/192=0.39465129397814\ldots<0.3946513$.

## Description

In [[S47968]] a single correction on 24 sites applies to the entire block. Here we use two such blocks and let each word on the first block select a correction on the second, and conversely. A third correction runs over all 48 sites. The two directions use the same table, with 23 overrides to a linear rule on each of two sets.

## Evidence

Section 12 of the proof. The verifier counts all $3^{48}$ original words by a table of $94^2$ pairs, checks every control phase is allowed and certifies $R^{156250}<2^{11839539}$.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
