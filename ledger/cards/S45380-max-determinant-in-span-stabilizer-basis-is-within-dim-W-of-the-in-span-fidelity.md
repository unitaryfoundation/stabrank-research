---
id: S45380
aliases: [S45380]
kind: theorem
title: max-determinant in-span stabilizer bases - for every stabilizer span W of dimension d, the in-span extent ratio is exactly 1/F(W), and the basis from the stabilizer states of W with largest Gram determinant has F(W)/d <= lambda_min <= lambda_in(W) <= d F(W)
status: proved
priority: normal
date: 2026-12-03
round: attacks/auto-S44540-max-volume
uses: [S0001, S44541]
assumes: []
concludes: []
related: [S44540, S43822, S44542, S44543, S44900, S43460]
proofs: [attacks/auto-S44540-max-volume/README.md#01-max-volume]
referees: []
superseded_by:
tags: [conditioning, extent, superspace, NORM-BASED]
lean:
statement_sha: fedb2063a35212f3
---

## Statement

Let $W\ne0$ be a subspace of $(\mathbb C^2)^{\otimes n}$ spanned by unit stabilizer states ([[S0001]]), with $d=\dim W$, and let $S(W)$ be a set of unit representatives of the stabilizer rays lying in $W$. For unit $u\in W$ let $F_W(u)=\max_{s\in S(W)}|\langle s|u\rangle|^2$ and $F(W)=\min_uF_W(u)$. Let $\xi_W$ be the in-span extent of [[S44541]] and $X(W)=\sup_{0\ne v\in W}\xi_W(v)/\|v\|^2$. For a basis $B$ of $W$ consisting of elements of $S(W)$ let $G_B$ be its Gram matrix, and let $\lambda_{\rm in}(W)$ be the largest $\lambda_{\min}(G_B)$ over such bases. Let $B^\star$ be such a basis with the largest $\det G_B$. Then:

1. every $s\in S(W)$ has all coordinates in the basis $B^\star$ of modulus at most $1$;
2. $X(W)=1/F(W)$;
3. $F(W)/d\le\lambda_{\min}(G_{B^\star})\le\lambda_{\rm in}(W)\le d\,F(W)$.

## Description

**Proof** (`attacks/auto-S44540-max-volume/README.md#01-max-volume`). NORM-BASED.
- (1) Cramer: replacing $b^\star_j$ by $s=\sum_i\beta_ib^\star_i$ multiplies the Gram determinant by $|\beta_j|^2$.
- (2) The atomic-norm duality of [[S44541]] (Lemma 1), with the dual vector taken in $W$.
- (3) Lower bound: a unit $v=\sum_ja_jb^\star_j$ has an in-span decomposition of $\ell^1$ norm at most $\sqrt{X(W)}$; by (1) and uniqueness of coordinates, $|a_j|\le\sqrt{X(W)}$, so $\|a\|^2\le d\,X(W)$. Upper bound: $G_B^2\succeq\lambda_{\min}G_B$, the argument of [[S44542]] kept per span.

**What it says.**
- IN-FID ([[S44540]]) with $(A,C)$ gives IN-SPAN ([[S43822]]) with $(A,C+1)$, through the max-determinant basis (reduction S45381). With [[S44542]], IN-FID and IN-SPAN are the same question up to one degree in each direction, on every span. [[S44543]] showed this on closed lists only; spans with many in-span stabilizer states do not separate the two.
- By (2), $X(W)$ and $F(W)$ are one quantity. With [[S44541]](1), IN-FID is a lower bound on the inradius of the absolutely convex hull of $S(W)$ inside $W$.
- A good in-span basis never has to be searched for: the max-determinant one is within a factor $d^2$ of the best.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent D (claim S44540, PR 165, ids S45380-S45419); awaiting a referee.
