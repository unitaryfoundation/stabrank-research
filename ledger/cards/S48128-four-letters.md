---
id: S48128
aliases: [S48128]
kind: lemma
title: "Four fixed letters reduce the cost of a term in product 433 by 2641193008"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48127]
assumes: []
concludes: []
related: [S48123]
proofs: [attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: bd9002cc8c4e6851
---

## Statement

In row 433 of pairs730.json the child at integer label $(64,0)$ admits a reduction of 2641193008 from its initial cost.

## Description

Use each of the 16 length-four prefixes made up of $B$ and $K$. In the normalization of Section 1 of PREFIX.md subtract $15w_2$ on words with one of those prefixes. This costs $16P_{21}$.

## Evidence

Seven labels change the count. The verifier reconstructs the row, checks the 24,458,380,800 new zeros and the 10,594,648,064 lost zeros and deducts the cost.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
