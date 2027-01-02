---
id: S48088
aliases: [S48088]
kind: theorem
title: "No finite full-piece count beats the three-letter split on any power of a three-letter configuration"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S43100, S43102, S43146, S43147, S48087]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 0b4636126d06f3ab
---

## Statement

Let $D=2^b$, $\dim A=D$. If $\sum_{g=1}^k v_g\otimes e_g\otimes e_g$ degenerates to a sum sharing $A$ and split at $B,C$ of $N$ pieces $E_{AB}(p_i)\otimes E_{AC}(q_i)$ with $p_iq_i=D$ in arbitrary bases of $A$, then
$$N\le\min_{0\ne f\in A^*}|\{g:f(v_g)\ne0\}|.$$
If the $v_g$ are products from at most three qubit lines per coordinate, $N\le(2/3)^b k$, sharp for the complete three-letter product.

## Description

All nonzero target slices have rank at least $N$. Along a converging sequence of restrictions the map at $A$ is eventually invertible. Transport a minimizing source covector by inverse transpose, normalize and pass to a subsequence. Its limiting slice has the claimed upper bound by closedness of matrix rank conditions. To count survivors choose one random annihilator per coordinate. The proof requires the full first dimension, so it leaves open asymptotic restriction with subexponential overhead.

## Evidence

See the proof in Section 6. Tensor powers of the cyclic three-letter split attain the count.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
