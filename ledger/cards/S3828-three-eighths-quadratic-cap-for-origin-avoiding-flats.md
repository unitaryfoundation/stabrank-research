---
id: S3828
aliases: [S3828]
kind: lemma
title: Quadratic cap 3/8 s_max C(n,2) on s_0 N_2 + N_3 for every origin-avoiding flat
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2560, S2561, S2700, S2721]
assumes: []
concludes: []
related: [S2723, S2726, S3825, S3826]
proofs: [attacks/round35-repair/W2-C-note.md#s3828]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [Dicke, layer-3, affine-flats, origin-dichotomy, successor]
lean:
statement_sha: 8db0374402f9a8bd
---

## Statement

For every affine flat $A\subseteq\mathbb F_2^n$ with $0\notin A$, with $N_r^{\mathrm{odd}}(A)$ as in [[S2561]],
$$s_0(A)\,N_2^{\mathrm{odd}}(A)+N_3^{\mathrm{odd}}(A)\ \le\ \frac38\,s_{\max}(A)\binom n2.$$

## Description

The outer bound of clause 3 of the refuted [[S2723]], and the last sentence of clause 2 of [[S2726]]. It holds with no hypothesis on $s_1(A)$. By [[S3825]], when $s_1(A)=0$ the left side is $|A\cap\Lambda_3|$.

The route's proof is wrong: it chains through [[S3826]], and that link fails. The proof here counts coordinate pairs: a pair counted by $N_2^{\mathrm{odd}}$ lies in no rainbow triple counted by $N_3^{\mathrm{odd}}$, so $3N_3^{\mathrm{odd}}\le s_{\max}(\binom{n-s_0}2-N_2^{\mathrm{odd}})$. Then optimize over $N_2^{\mathrm{odd}}\le\frac{s_{\max}}2(n-s_0)$.

## Evidence

Proof: `attacks/round35-repair/W2-C-note.md`, section S3828, from the sketch in `attacks/round35-repair/referee-R06.md` (note on S2726).

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2723, clause 3, and of the last sentence of S2726, clause 2.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Correct. Pair count $3N_3\le\sigma(\binom Q2-N_2)$ valid. Final polynomial identity recomputed: $48(\dots)=y^2+7y+12s_0=(y+3)(y+4)+12(s_0-1)\ge0$. |
