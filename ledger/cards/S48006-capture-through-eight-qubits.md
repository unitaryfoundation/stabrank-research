---
id: S48006
aliases: [S48006]
kind: theorem
title: "Subadditive capture holds through eight qubits"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S41819, S48005]
assumes: []
concludes: []
related: [S41673, S41671, S42042]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, norm-based, sparsification]
statement_sha: a03ef8441d1c97f2
---

## Statement

For $1\le n\le 8$, every stabilizer span $W$ satisfies $\|P_W T^{\otimes n}\|^2\le F^n\dim W$ with $F=\cos^2(\pi/8)$.

## Description

NORM-BASED. [[S41819]] covers dimensions at most two. Apply [[S48005]] in dimension three and $4F^8>1$ for all higher dimensions. The first pair left by these results for [[S41673]] is $(9,4)$.

## Evidence

Section 5 and the rational check of the dimension cutoff.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
