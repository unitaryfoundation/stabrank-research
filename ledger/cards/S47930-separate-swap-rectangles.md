---
id: S47930
aliases: [S47930]
kind: proposition
title: "The partial swaps may use different rectangles for different codewords"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S47900, S47903, S47904, S47912, S47915, S47923]
assumes: []
concludes: []
related: [S47918, S47922, S47926]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based, planar-stability, asymptotic-spectrum]
statement_sha: 6cf992cd22db7ebb
---

## Statement

In [[S47923]] one may replace the moment condition with the following. Fix a finite list $u_i$ with $0<u_i<1$, $\lambda_i=4(1-y_{u_i})/W_{u_i}\in(0,1)$ and $d_i=4L_x(u_i)/W_{u_i}$. If there is a partition of the nonzero codewords into classes $D_i$ such that
$$
 \sum_i\sum_{z\in D_i}2^{k d_i-\lambda_i |z|}\le 2^{-\epsilon k}
$$
for a fixed $\epsilon>0$, the same rank budget follows.

## Description

The new condition bounds the sector sizes. Group the nonidentity swaps by class before applying the inner rectangle estimate. Pay each transport cost separately. Only then sum the classes at the common outer sites, paying a constant above the maximum price. This preserves the linear saving in every compatible system. The same unchecked input [[S47912]] applies.

## Evidence

Section 10.1. The proof only replaces the two uses of the single moment estimate in Sections 1–5.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
