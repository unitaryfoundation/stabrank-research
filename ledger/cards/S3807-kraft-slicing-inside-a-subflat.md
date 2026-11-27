---
id: S3807
aliases: [S3807]
kind: proposition
title: Kraft slicing inside a subflat - every direction has an unpunctured translate
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2480, S3806]
assumes: []
concludes: []
related: [S2483, S2486, S2488, S3805]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round36-referee/referee-N80.md]
superseded_by:
tags: [cells, punctured-flat, kraft-inequality, round35]
lean:
statement_sha: 119198b13226d6aa
---

## Statement

Let $F\subseteq A$ be affine flats with $\mathrm{codim}_A(F)=r$, let $\{B_l\}_{l\in S}$ be a finite family of affine subflats of $A$ with $c_l=\mathrm{codim}_A(B_l)$, and let $1\le d_0\le\dim F$. If
$$\sum_{l\in S:\ B_l\cap F\ne\emptyset}2^{-\mathrm{codim}_F(B_l\cap F)}<2^{-d_0}\qquad\Big(\text{in particular if }\sum_{l\in S}2^{-c_l}<2^{-(d_0+r)}\Big),$$
then every $d_0$-dimensional linear subspace $U\le\mathrm{dir}(F)$ has a translate $W=x_0+U\subseteq F\setminus\bigcup_{l\in S}B_l$.

## Description

The slicing conclusion of [[S2483]](3), true as sealed, without the side clauses on $c_l(F)$ that are false (see [[S3806]]). It does not ask how $F$ was built, so it applies to the slice of [[S3805]] and to any other subflat. Together with [[S3805]] it is the mixed low/high slicing of the route.

Proof. The hypothesis forces $\mathrm{codim}_F(B_l\cap F)\ge1$ for the active $l$, since a term equal to $1$ would exceed $2^{-d_0}\le\frac12$. So [[S2480]](2) applies inside the ambient flat $F$ to the proper subflats $B_l\cap F$. The parenthesis: by [[S3806]], $2^{-\mathrm{codim}_F(B_l\cap F)}\le2^{r-c_l}$ for each active $l$.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 3.1(3) and its proof.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2483, clause 3.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N80.md`): Correct. Term 1 is excluded by $<2^{-d_0}\le\frac12$; S2480(2) inside $F$; S3806 gives $\mathrm{codim}_F\ge c_l-r$ for the parenthesis. Inactive $l$ miss $F$ anyway. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
