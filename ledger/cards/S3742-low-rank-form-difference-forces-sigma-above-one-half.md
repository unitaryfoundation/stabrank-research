---
id: S3742
aliases: [S3742]
kind: lemma
title: A nonzero form difference of rank below 2s forces the QUP bias Sigma above 1/2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2324]
assumes: []
concludes: []
related: [S3511, S2385, S3508, S3740, S3741]
proofs: [attacks/round35-repair/succ-13-15-note.md#s3742, writeup/qup2.tex]
referees: [attacks/round37-referee/referee-R04.md]
superseded_by:
tags: [stabilizer-rank, quadratic-phases, qup, bias]
lean:
statement_sha: c70602b662d6dd5d
---

## Statement

Let $g=\sum_{j=1}^s c_j i^{a_j}$ ($s\ge 2$) be a combination of quadratic phases on $\mathbb F_2^n$ with bilinear forms $B_1,\dots,B_s$ and bias $\Sigma$ as in [[S2324]](2). If $B_{j_1}\ne B_{j_2}$ and $\mathrm{rk}_{\mathbb F_2}(B_{j_1}-B_{j_2})<2s$ for some $j_1,j_2$, then $\Sigma>1/2$.

## Description

Corrected form of the last clause of the refuted [[S3511]], which said that low rank places a pair in "the clustering regime ($\Sigma>1/2$, Case 2)" of [[S2324]]. [[S2324]] has no Case 2, and a single pair contributes more than the one term $2^{-r/2}$: every element of a coset of $2\mathbb Z_4^{s-1}$ has the same rank, so the pair contributes at least $2^{s-1-r/2}$. The clause therefore needs $r\ne0$ and $r<2s$, and the conclusion is only that the hypothesis $\Sigma\le1/2$ of [[S2324]](2) fails. Pieces with equal forms, for instance the $2^{t_l(B)}$ states of one piece ([[S3508]]), contribute nothing.

## Evidence

Proof in `attacks/round35-repair/succ-13-15-note.md`, section S3742. The definitions of $\Lambda$ and $D_a$ are in `writeup/qup2.tex`, Section 2.

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as a successor of S3511.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R04.md`): Correct. With `qup2.tex` definitions, the $2^{s-1}$ elements of $a+2\mathbb Z_4^{s-1}$ all have $\rho=r\ne0$, so $\Sigma\ge2^{s-1-r/2}\ge2^{-1/2}$; both index cases checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
