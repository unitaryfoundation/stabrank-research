---
id: S48094
aliases: [S48094]
kind: theorem
title: "Four-Pauli improvement at a fixed point is equivalent to a strict test on the four-entry polynomial multiplication tensor"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S41561, S43100, S48082, S48085]
assumes: []
concludes: []
related: [S43103, S43105, S48086, S48087]
proofs: [attacks/auto-S46744-shared-label/PENCIL.md, attacks/auto-S46744-shared-label/verify_pencil.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: e1df4475c427ea71
---

## Statement

For $t=d(B,C)>0$, put $P_n=\sum_{j=0}^{n-1}(a_0 b_j c_j+a_1 b_j c_{j+1})$, $g_n=\phi(P_n)^{1/t}$, $h_n=\phi(P_n^\top)^{1/t}$ with transpose exchanging $B,C$, $K=(g_1+h_1)/3$ and $Z=\phi(L_T)^{1/t}/4$ for the full one-copy orbit of [[S48085]]. Let $d=\max(g_2-g_1-K,h_2-h_1-K)$. Under AVZ Lemmas 4.6 and 4.10, $0\le d/4\le Z-K\le\min(g_2-g_1-K,h_2-h_1-K)$. Equivalently $Z>K$ iff some $2\times b\times c$ tensor $S$ has $\phi(S)^{1/t}>(2K-g_1)b+(g_1-K)c$.

## Description

The two concave sequences have the same limiting increment. By padding a square pencil by a shared label and interpolating through cyclic operators, this increment bounds its normalized price from above. Cutting the four-cycle into pieces of lengths one and two gives the converse. Completing an arbitrary rectangle to a square gives the last equivalence.

## Evidence

PENCIL.md Section 1 proves these statements. The verifier checks the cycle cuts and companion maps. This proves a test for strict improvement without deciding the test.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
