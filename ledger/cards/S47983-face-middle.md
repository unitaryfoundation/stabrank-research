---
id: S47983
aliases: [S47983]
kind: theorem
title: "3945 words per 32 extra face states give exact exponent log2(3945)/32"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0300, S3600, S3611, S4315, S47978]
assumes: []
concludes: []
related: [S47985, S47986]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [face-centre, upper-bound, exponent, word-dictionary]
statement_sha: 59a4d5f4c7481513
---

## Statement

In the dictionary of [[S4315]], $R_{j+16}\le3945R_j$ for every $j\ge1$. Hence $\chi(F^{\otimes(4+32l)})\le3\cdot3945^l$ for $l\ge0$ and $c_F\le(\log_2 3945)/32=0.37330654952815\ldots <0.37330655$.

## Description

A second 24-word identity has two slots with counts $7,8,9$ in some order. Use it twice between the two different groupings of Bevins's table in [[S47978]]. Reading the word costs backwards, $(6,9,9)$ becomes $(57,63,69)$ and then $(441,504,555)$. The final scalar cost is $3\cdot441+3\cdot504+2\cdot555=3945$. Using [[S47978]] twice costs 3969.

## Evidence

Sections 16.1 and 19.1. The verifier checks both full tables over $\mathbb Z[z]$, all three substitutions and all transfer counts. The upper bound is independent of the exhaustiveness of the search in [[S47986]].

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
