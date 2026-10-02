---
id: S0041
aliases: [S0041]
kind: definition
title: layer Lambda_k, pieces, high/low threshold T, multiplicity K, depth
status: stated
date: 2026-09-27
round: attacks/round23-capture
uses: [S0001, S0004]
tags: [definition, capture, exact]
statement_sha: 3d8b96041ed769f0
---

## Statement

$\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$, $N=\binom nk$, so $D^n_k=N^{-1/2}\mathbf 1_{\Lambda_k}$; $D_k(d)=\sum_{j\le k}\binom dj$. A decomposition of the layer is $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\,\tau_l\mathbf 1_{A_l}$ with $A_l$ affine flats (pieces), $\tau_l$ Clifford phases on $A_l$ and $b_l\in\mathbb C$ (exact) or an approximant in the sense of [[S0040]]. For a threshold $T$, a piece is low if $\dim A_l\le T$ and high otherwise; $U$ is the union of the low supports; the multiplicity $K$ is the maximum number of high supports through a point off $U$. For exact decompositions with $b_l\in\mathbb Q(i)$ the (2-adic) depth is the maximal $\varpi$-adic valuation deficit of the coefficients, $\varpi=1+i$.

## Description

Shared vocabulary of the capture programme. Class theorems are stated in terms of $K$, dimension patterns, rooting and depth; "padding" means adding pieces to push a family out of a class ([[S0050]]).

## Evidence

`attacks/round23-capture/README.md`, `attacks/round24-k5/00-brief.md`, `10-exact.md`.

## History

- 2026-10-02 card created (backfill of rounds 23–24).
