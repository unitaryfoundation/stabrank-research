---
id: S41803
aliases: [S41803]
kind: lemma
title: "Random outer linear codes suppress the total weight of competing partial swaps"
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: []
related: [S41802]
proofs: [attacks/round65-exponent/exponent-proof.md#s41803-random-outer-codes-suppress-the-remaining-swap-patterns]
referees: [attacks/auto-S41807-referee-partial-swap-chain/02-referee-S41803.md]
tags: [partial-swap, coding, probabilistic-method]
statement_sha: 9afde8277da104e0
---

## Statement

Let $C_0\le\mathbb F_2^L$ be a binary linear code. For integers $b_i\ge1$, put $d_b(z)=\sum_{i=1}^L b_i z_i$, interpreting bits as integers. For $\lambda>0$ define
$$
 I_0=-\log_2\!\left(\frac1{|C_0|}\sum_{z\in C_0} 2^{-\lambda d_b(z)}\right).
$$
For every $0<I'<I_0$, every sufficiently large $m$ admits a subspace $H\le C_0^m$ of dimension $r=\lfloor mI'\rfloor$ such that
$$
 \sum_{0\ne h\in H}2^{-\lambda d_b^{(m)}(h)}
 \le (2^r-1)2^{-mI_0} <2^{-m(I_0-I')},
 \qquad d_b^{(m)}(h)=\sum_{j=1}^m d_b(h^{(j)}).
$$
If all words of $C_0$ have ordinary Hamming weight divisible by eight, so do all words of $H$ in the original $mL$ control coordinates.

## Description

Pick a random linear map $G:\mathbb F_2^r\to C_0^m$ by giving basis vectors independent uniform images. Each nonzero input has uniform image, so its expected contribution factors across $m$ blocks as $2^{-mI_0}$. Some map achieves at most the mean sum. For large $m$ that sum is below one, whereas any nonzero kernel element would contribute one. Its image is therefore the desired dimension-$r$ space. The divisibility assertion follows by adding the ordinary weights of the $m$ blocks.

## Evidence

The proof note applies the probabilistic method to the error sum in [[S41802]]. The weighted support counts elementary swaps. Ordinary control-word weight is the quantity needed for the subsequent Clifford phase correction.

## History

- 2026-11-27 Added in round 65 for the explicit lower bound on the exact stabilizer-rank exponent.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/02-referee-S41803.md`, fresh-context subagent, agent B's pull request 21): Correct; minor remark that injectivity of the random map holds for every $m\ge1$, not only for large $m$. Status set to refereed.
