---
id: S48050
aliases: [S48050]
kind: lemma
title: "One final parity check removes a basis with a weighted error estimate"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043]
assumes: []
concludes: []
related: [S48047, S48042]
proofs: [attacks/auto-S48042-adaptive-sampling/BASIS.md, attacks/auto-S48042-adaptive-sampling/verify_basis.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 8ac920a0f0e4f370
---

## Statement

Take $w\ge0$ on the binary cube with $w(0)=0$, $p=2/L$ for $L=2^r$ and $r\ge1$, and independent word proposal probabilities $a_x$ with $a_0=0$. There is an $r$-row binary matrix $G$ with
$$
 L\sum_{x\in\ker G}w(x)\le \sum_xw(x)-\sum_x a_x w(x)+2D_1/p,
 \quad D_1=\sum_{j\ge1}\frac{p^{2j}}{(2j)!}\sum_z w(z) a^{*(2j)}(z),
$$
where $*$ is ordinary unnormalized convolution on the binary cube.

## Description

Choose all but the last row independently. Find a basis among proposals in the surviving kernel and make the last row take value one on that basis. Only even sums can cause a loss. Count independent sets before extending the sum to all tuples.

## Evidence

BASIS.md, Section 1. The ordered refinement in Section 3 is computed by the verifier.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
