---
id: S48117
aliases: [S48117]
kind: lemma
title: "A binary comparison space counts GHZ triples after any logical stabilizer input"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S0001, S41567]
assumes: []
concludes: []
related: [S48114]
proofs: [attacks/auto-S46744-shared-label/JOINT.md, attacks/auto-S46744-shared-label/verify_joint.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: e41d4cd5f74d6910
---

## Statement

Let $S$ be the stabilizer check space of a code encoding $k$ qubits into three sites with no local checks. Work with binary Pauli labels. Write $V=S^\perp/S$ and $W_i\subset V$ for the logical subspace supported on site $i$. In the space $X$ of triples of local labels $(p_A,p_B,p_C)$ whose pair sums lie in $S^\perp$, define $Y_A=[p_B+p_C]$ and cyclically. Let $Q$ be the image of $(Y_A,Y_B)$, and $g_0$ its kernel dimension.

Then $\dim Q=2k$ and the two components of every pair in $Q$ commute. For any logical Lagrangian $L$ the number $s_i$ of pure bits at site $i$ is $\dim(W_i\cap L)$ and the number $g$ of GHZ triples of the encoded stabilizer satisfies
$$g+\sum_i s_i=g_0+\dim(Q\cap (L\oplus L)).$$

## Description

Count the dependencies between two syndrome tests, then count triples that agree modulo the output stabilizer. The latter count separates into pure local bits and GHZ triples under the tripartite normal form.

## Evidence

JOINT.md, Sections 2 and 3. The extended run of verify_joint.py compares 1,794,946 inputs with the codimension of the span of checks missing one site.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
