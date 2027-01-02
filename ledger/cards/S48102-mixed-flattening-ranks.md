---
id: S48102
aliases: [S48102]
kind: lemma
title: "Mixed flattening test for a degeneration of diagonal configurations"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S43146, S48088]
proofs: [attacks/auto-S46744-shared-label/MIXED.md, attacks/auto-S46744-shared-label/verify_mixed.py]
referees: []
superseded_by:
tags: [tensor-rank, degeneration]
statement_sha: 9983dc2b923dc4b5
---

## Statement

For a diagonal configuration with vectors $v_a$ in $n$ qubits, suppose a sequence of local maps with first map $L_j$ tends to a sum of pieces $Y_i$ with independent spaces at $B,C$. Write $r_S$ for the rank across $BA_S$ versus $CA_{S^c}$, omitting absent legs. For all sufficiently large $j$ and all subsets $S$, $\sum_i r_S(Y_i)\le\sum_a r_S(L_j v_a)$.

## Description

The output matrix is block diagonal. Each mapped term contributes at most the rank on the indicated subset and matrix rank cannot increase in the limit.

## Evidence

Section 1 of MIXED.md gives the proof for every length.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
