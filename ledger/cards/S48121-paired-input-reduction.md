---
id: S48121
aliases: [S48121]
kind: theorem
title: "A common center reduces pairwise stabilizer maps above h over two to the full Pauli price"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S46740, S48082, S48118, S48119, S48120]
assumes: []
concludes: []
related: [S43105, S48115]
proofs: [attacks/auto-S46744-shared-label/JOINT.md, attacks/auto-S46744-shared-label/verify_joint.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 3097f6b09f40ff7c
---

## Statement

Fix a tripartite spectral point $\phi$ as in [[S48119]]. For the full single-input Pauli maps $L_i$ in [[S46740]] define $\gamma$ as the maximum of zero and $\log_2\phi(L_i(T))-1-d_\phi(j,\ell)$ over the three choices of $i$, with $j,\ell$ the other two sites. Let $D$ be a product of stabilizer maps on disjoint blocks of one or two inputs, with outputs grouped at the three sites. For $n$ total inputs,
$$\log_2\frac{\phi(DT^{\otimes n})}{K(D)}\le n\max(\gamma,h/2)+1.$$
When $\gamma\ge h/2$ the best asymptotic exponent in this class equals $\gamma$.

## Description

For a pair with both logical inputs retained, a kernel of dimension four gives a Pauli subset. Every other case gains at most h per pair over the asymptotic stabilizer cost. Sum the individual target costs and apply the one-bit estimate to the full product. Under the square matrix multiplication upper bound of 9/4 the threshold is at most 1/16. This leaves the best exact lower exponent unchanged.

## Evidence

JOINT.md, Section 6 and the statement in Section 1. The Pauli subset step uses the semidirect-sum inequality via S48082.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
