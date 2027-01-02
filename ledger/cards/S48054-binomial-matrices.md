---
id: S48054
aliases: [S48054]
kind: lemma
title: "Binomial coefficients factor the Hamming ball kernel into finitely many matrices"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S0001, S48045, S48048]
assumes: []
concludes: []
related: [S48042, S48049, S48055]
proofs: [attacks/auto-S48042-adaptive-sampling/BINOMIAL.md, attacks/auto-S48042-adaptive-sampling/verify_binomial.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, lower-bound, product-states]
statement_sha: cf4e8e5b89011a13
---

## Statement

For $t=3-2\sqrt2$, $0\le m<n/2$, take $f_j(i)=t^i(1-t^2)^{j/2}\binom{m-i}j$ for $i\le m$ and $f_j(i)=0$ otherwise. Then $K_d=\sum_{j=0}^m\sum_{x\in\mathbb F_2^n}f_j(|x|)f_j(|x+z|)$, $|z|=d$, satisfies
$$
 tK_d-K_{d+1}=t^{2m+1}[w^m v^m](w+v)^d(1+wv)^{n-d-1}
$$
for $0\le d<n$. In particular $K_d\le t^d K_0$.

## Description

This gives the same normalized correlations as [[S48048]] with a different distribution of the diagonal weights. There are only $m+1$ matrices. A cutoff in the trace estimate retains a factor given by a geometric sum in the Hamming weight.

## Evidence

BINOMIAL.md Sections 1–2 derive the trace estimate and generating function. The verifier checks 2522 recurrences through 24 qubits.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
