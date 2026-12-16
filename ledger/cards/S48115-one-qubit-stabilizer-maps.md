---
id: S48115
aliases: [S48115]
kind: theorem
title: "Five cases suffice for one-qubit stabilizer maps into three parties"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S0001, S41561, S41567, S46740, S48114]
assumes: []
concludes: []
related: [S43105, S48082]
proofs: [attacks/auto-S46744-shared-label/LIFTS.md, attacks/auto-S46744-shared-label/verify_lifts.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 8b11032cc72d9ef3
---

## Statement

Fix a complex tripartite spectral point $\phi$ and let $s$ be the sum of its wire distances. Let $D$ be a product of $n$ maps, one per input qubit, each with a nonzero stabilizer Choi vector and three output registers. Group the output registers by party. Write $K(D)$ for the largest value of $\phi(Dv)$ on stabilizers $v$. All logarithms are binary.

For every $n$ the maximum of $\log(\phi(DT^{\otimes n})/K(D))/n$ over these maps equals the maximum of zero and five numbers. Three are $\log\phi(L_J(T))-1-d(K,N)$ for the full Pauli map of [[S46740]] on party $J$ with labels at the two other parties $K,N$. The others are $\log\phi(W((1,a)))-\max(2,s)$ for $a=e^{i\pi/4}$ or $a=\sqrt2-1$ in [[S48114]]. One repeated map attains the maximum.

## Description

The first computational slice has the tripartite stabilizer normal form. The other differs by a Pauli. Zero, one or two independent shifts on the shared bits give the complete case analysis. The result does not cover joint operations on several inputs.

## Evidence

Sections 1–4 of LIFTS.md. The verifier checks the binary reduction on 4,680 choices through three shared bits. The proof applies to all output dimensions.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
