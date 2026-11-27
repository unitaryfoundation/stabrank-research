---
id: S4381
aliases: [S4381]
kind: theorem
title: Exactly nine profiles of S4380 have a rank-6 quadratic realisation
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S3789, S4380]
assumes: []
concludes: []
related: [S3400, S3404, S3405, S4383]
proofs: [attacks/round38-prove/P07-note.md#sec-1, attacks/round38-prove/P07-note.md#sec-2, attacks/round38-prove/P07-note.md#sec-6]
referees: [attacks/round38-prove/referee-Q13.md]
superseded_by:
tags: [round38, single-flat, M7, reed-muller, realisation]
lean:
statement_sha: d28e0627fb70794f
---

## Statement

Let $q_1,\dots,q_7:\mathbb F_2^m\to\mathbb F_2$ be polynomials of degree $\le2$ with $q_l(0)=0$, such that $N(y,l)=(-1)^{q_l(y)}$ has rank $6$ with primitive nullvector $w$. Then $(|w_1|,\dots,|w_7|)$, sorted, is one of
$$(0,0,0,0,0,1,1),\ (0,0,0,1,1,1,1),\ (0,0,1,1,1,1,2),\ (0,1,1,1,1,1,1),\ (0,1,1,1,1,2,2),$$
$$(1,1,1,1,1,1,2),\ (1,1,1,1,1,2,3),\ (1,1,1,1,2,2,2),\ (1,1,1,2,2,2,3),$$
and each of these nine occurs for some $m$.

## Description

Successor of S3400(2) and of the realisability part of S3400(3). What was wrong with the root: it calls 15 profiles realisable. The six profiles $(0,1,1,1,1,1,3)$, $(0,1,1,1,2,2,3)$, $(1,1,1,1,2,2,4)$, $(1,1,1,1,2,3,3)$, $(1,1,1,2,2,3,4)$, $(1,1,2,2,2,3,3)$ have no realisation for any $m$. The first two are S3789 with an inactive column. The sealed clause 2, that the six profiles with $|Q_w|\le7$ have no realisation, is true and is contained here.

Method: products of columns give $\mathbb F_2$-polynomials of degree $\le2$, so any set of rows cut out by an affine functional of the bits has density $0$ or at least $\frac14$. Rank 6 forces the rows that the cuts need. In $(1,1,1,1,2,2,4)$ an extra identity $(1+u)(1+v)=D$ makes $uv$ quadratic. At most four non-empty disjoint parts can exist, and in each of the twelve excluded profiles there would be more, or four parts of density $\frac14$ with a further split that rank forces.

Realisations: on $\mathbb F_2^3$ a function has degree $\le2$ iff it has even weight, so rows are listed with even bit columns. Lower weight profiles are padded with fresh variables.

Consequences: $\max|w_l|\le3$, $\sum|w_l|\le12$. The Class II of S3400 is three profiles, closed by S4383.

## Evidence

- `attacks/round38-prove/P07-note.md`, sections 1, 2, 6.

## History

- 2026-10-31 created in round 38 by agent P07, successor of S3400(2), (3).
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q13.md`): Correct. Twelve exclusions (ten by density, two by S3789) and nine realisations rechecked entry by entry, with every parity column and rank. $21-12=9$. |
- 2026-10-31 attacks/round38-prove/P07-report.md: successor of S3400(2), (3); exactly nine profiles are realisable.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
