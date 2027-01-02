---
id: S47923
aliases: [S47923]
kind: proposition
title: "The planar rank budget with arbitrary maps on the opposite side of each reconstruction"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S47900, S47903, S47904, S47912, S47915]
assumes: []
concludes: []
related: [S47918, S47922]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based, planar-stability, asymptotic-spectrum]
statement_sha: f5be9b5f1de446ee
---

## Statement

Let $x,u,b\in(0,1)$, $y_t=\sqrt{1-t^2}$, $W_t=2(t+y_t)$, $L_x(t)=1-xt-y_xy_t$ and $\lambda=4(1-y_u)/W_u\in(0,1)$. Along any infinite sequence of increasing integers $k$ let $D\le\mathbb F_2^k$ be a subspace of dimension $r$ satisfying
$$
 \sum_{z\in D\setminus\{0\}}2^{-\lambda|z|}\le 2^{-\gamma k}
 \quad\text{for a fixed }\gamma>4L_x(u)/W_u .
$$
Let $U=U_s$ for a basis matrix and any sector as in [[S47915]]. Let $W_1,W_2$ be complex $4^k\times4^k$ matrices each of which, read as a tensor on $k,k,2k$ qubits, is a sum of at most $N\ge1$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$ with $s'$ a scaled stabilizer state on $k,k,\ell$ qubits ([[S0001]]) and $K$ an arbitrary linear map from $\ell$ to $2k$ qubits. Suppose
$$
 2^{2r-2k}\|(U-W_1)(U-W_2)^*\|_F^2\longrightarrow0.
$$
Then
$$
 \liminf_{k\to\infty}\frac{(1+b)\log_2 N-(1-b)(2k-\ell)+2kL_x(b)}{k}\ge0 .
$$

## Description

NORM-BASED. Expand $UU^*$ as $W_1U^*+(U-W_1)W_2^*$ plus the product of errors. For each of the two main terms, one side uses a reduced triangle and its partner is a local map at the origin followed by two full wires. This gives the budget in [[S47918]] with a different error hypothesis. It uses the unchecked comparison [[S47912]].

## Evidence

Sections 1, 2 and 5 of the proof. In Section 1 replace the asymptotic moment exponent by the fixed lower bound on the decay stated here.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
