---
id: S4382
aliases: [S4382]
kind: lemma
title: Smith exponents of a 6x6 sign block at M=7 are at most 2 unless the nullvector has weight 2 or 4
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S3401, S3791]
assumes: []
concludes: []
related: [S3400, S3405, S4380]
proofs: [attacks/round38-prove/P07-note.md#sec-4, attacks/round38-prove/P07-note.md#sec-6]
referees: [attacks/round38-prove/referee-Q13.md]
superseded_by:
tags: [round38, single-flat, M7, smith-normal-form]
lean:
statement_sha: cd43f0f4575cda10
---

## Statement

Let $M_0$ be a $6\times7$ matrix with entries $\pm1$, of rank $6$, with primitive nullvector $w\in\mathbb Z^7$ of weight not in $\{2,4\}$, and let $w_{l_*}$ be odd. Then the $2$-adic Smith exponents of the $6\times6$ block obtained by deleting column $l_*$ are $(0,1,1,1,1,1)$ or $(0,1,1,1,1,2)$.

## Description

The true part of the sentence in S3400(3) that exponent 3 occurs only in weights 2 and 4. No claim is made here that it does occur there.

Proof: $k\max|w_l|\le5$ (S3401(2)) gives $k\le2$ if $\max|w_l|\ge2$. If $\max|w_l|=1$ the weight is even, so it is 6, and the note's Lemma 4.1 gives $k\le3$: writing rows as $(z;v)$ with $v=\mathbf 1$ or $v=\mathbf 1-2e_i-2e_j$, the minors of the $v$ part are $\pm16$ on forests (S3791(3)) and spanning trees of $K_{3,3}$, and $|\det|=16|u\cdot z|$ with $u$ the row relation, $\|u\|_1\le6$. Then $v_2\det=5+v_2(k)$.

## Evidence

- `attacks/round38-prove/P07-note.md`, Lemma 4.1, Lemma 6.2.

## History

- 2026-10-31 created in round 38 by agent P07, partial successor of S3400(3).
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q13.md`): Minor. Lemma 4.1 ($k\le3$) holds: adjugate formula, forest and tree minors, both cases. Then $v_2\det=5+v_2(k)$ with exponents $\ge1$ after the first. Same S3401 scope slip as S4380. |
- 2026-10-31 attacks/round38-prove/P07-report.md: true part of the Smith sentence of S3400(3).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
