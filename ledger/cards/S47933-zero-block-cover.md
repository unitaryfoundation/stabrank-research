---
id: S47933
aliases: [S47933]
kind: proposition
title: "A cover of the zero blocks lowers the price of a partial-swap sum"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S47900, S47903, S47904, S47912, S47915, S47923, S47930]
assumes: []
concludes: []
related: [S47918, S47922, S47932]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based, planar-stability, asymptotic-spectrum]
statement_sha: d44debaafd3fe566
---

## Statement

In [[S47930]] allow the following additional choice in any class. Write $k=103m$ and $j(z)$ for the number of zero blocks in a partition into blocks of length 103. For directions $X,U,C$ at parameters $x,u,a$, choose $l>0$ and $0\le p<1$. Put $\alpha=lW_a/W_u$, $g=412(1+l-\|U+lC\|)/W_u$ and $d=4(L_x(u)+l L_x(a))/W_u$. Keep $\lambda=4(1-y_u)/W_u\in(0,1)$. In the moment condition for that class one may use
$$
 2^{kd-\lambda|z|}
 (1-p+p2^{g/\alpha})^{-\alpha j(z)}(1-p)^{-\alpha(m-j(z))}
$$
as the contribution of $z$.

## Description

Group words by a common subset of their zero blocks. The corresponding identity wires can go straight to the second rectangle. A covering family and an average over sizes of subsets account for the extra cost of grouping there. The same unchecked input [[S47912]] applies to the final rank comparison.

## Evidence

Sections 12.1–12.2. A binomial identity bounds the additional cost without an asymptotic estimate for the binomial coefficients.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
