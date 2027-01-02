---
id: S48245
aliases: [S48245]
kind: theorem
title: "Exact stabilizer rank of every symmetric qubit state has upper exponent below 0.38987"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48242, S48243, S48244]
assumes: []
concludes: []
related: [S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/verify.py]
referees: []
superseded_by:
tags: [T-state, Dicke, spanning, upper-bound]
statement_sha: 4975fc05bd7014ee
---

## Statement

For some $`\epsilon>0`$, the symmetric subspace of $n$ qubits is contained in the span of $`O(2^{(0.38987-\epsilon)n})`$ stabilizers. In particular $`c_T\le c_{\rm sym}<0.38987`$.

## Description

This sharpens the explicit 0.390 threshold of Tang et al. (arXiv:2612.26983, Theorem 1). It applies to exact rank and to all Dicke states.

## Evidence

Section 3 combines the balanced spanning lemma, the face substitution and the mask cost estimate. The proof is independent of the inputs to lower bounds.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
