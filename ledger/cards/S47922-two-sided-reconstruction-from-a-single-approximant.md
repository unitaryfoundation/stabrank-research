---
id: S47922
aliases: [S47922]
kind: proposition
title: "Two independent reconstructions from one approximant give a product of errors small enough for planar stability"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S47915]
assumes: []
concludes: []
related: [S47916, S47917, S41804, S41813]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, T-state, CCZ, norm-based]
statement_sha: e78855124e0e712f
---

## Statement

Let $k,D,G,r,M,\mathcal S_s,U=U_s$ be as in [[S47915]], including the weight condition there, with $|\mathcal S_s|\le M$. Put $d=4^k$, $J=2k$, $\ell=\lceil2k-r/2+2\log_2(k+1)\rceil$ and $\theta=2^{-2k}+16M2^{-\ell}$. Let $\psi$ be either $(CCZ|+++\rangle)^{\otimes k}$ or $T^{\otimes3k}$, where $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$. In the T case suppose additionally that $\sum_i z_i z'_i z''_i=0$ in $\mathbb F_2$ for every $z,z',z''\in D$, including repetitions.

If $\|f-\psi\|_2\le1/2$ and $\chi(f)\le R$ ([[S0001]]), there exist two complex $d\times d$ matrices $W_1,W_2$ such that

1. Each $W_i$, read as a tensor on registers of $k,k,2k$ qubits, is the sum of at most $JR$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$ with $s'$ a scaled stabilizer state on registers of $k,k,\ell$ qubits and $K$ an arbitrary linear map from $\ell$ to $2k$ qubits.
2. With $*$ denoting conjugate transpose,
$$
 \frac{2^{2r}}{d}\|(U-W_1)(U-W_2)^*\|_F^2\le 2^r\theta^2.
$$
The right side tends to zero as $k\to\infty$ uniformly for $0\le r\le k$.

## Description

NORM-BASED. Each trial uses the same fixed approximant with fresh Clifford signs and a linear hash. Projecting onto the joint column space bounds the expected squared error of each column by $\theta$. Independent Pauli signs on the Bell basis diagonalize the two expected Gram matrices. Their trace pairing gives the square of the error bound. This removes the paired input of [[S47916]] and [[S47917]].

## Evidence

Sections 3–5 of the proof. The verifier checks fault phases, syndrome filtering, local Bell signs and the trace identity for small complex examples.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
