---
id: S3629
aliases: [S3629]
kind: lemma
title: Extension subflats have degree at most c_j+1 on a hub subflat, hence the Reed-Muller count on disjoint extensions
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2940]
assumes: []
concludes: []
related: [S3270, S3630]
proofs: [attacks/round35-repair/succ-01-note.md#sec-7]
referees: [attacks/round36-referee/referee-N87.md]
superseded_by:
tags: [round35, ambient-subflat, reed-muller]
lean:
statement_sha: e65122760c4b52db
---

## Statement

Let $m\ge3$, $S\in\binom{H_{\mathrm{deep}}}{m-1}$, $b\in W_S$ with $F_0=A_{S,b}$ non-empty of dimension $d_0$, let $l^{(1)},\dots,l^{(r)}\in H_{\mathrm{deep}}\setminus S$ be distinct, $T_j=S\cup\{l^{(j)}\}$, $a^{(j)}\in W_{T_j}$ restricting to $b$, $G_j=A_{T_j,a^{(j)}}$, and $c_j=\mathrm{codim}_{F_0}(F_0\cap A_{l^{(j)}})$ with $c_{\max}=\max_jc_j$. Then $\mathbf 1_{G_j}|_{F_0}$ has $\mathbb F_2$-degree at most $c_j+1$. If the $G_j$ are non-empty and pairwise disjoint, then $r\le\sum_{i=0}^{c_{\max}+1}\binom{d_0}i$.

## Description

The sound half of S3270 (clause 1, which the review keeps, and the Reed-Muller half of clause 2). $G_j\subseteq F_0$ by S2940(3). It is cut out of $F_0$ by the $c_j$ equations of $F_0\cap A_{l^{(j)}}$ and one relative parity, so its indicator is a product of at most $c_j+1$ affine forms. Disjoint non-zero functions are independent in $\mathrm{RM}(c_{\max}+1,d_0)$. No card uses this at present; it is kept because S3270 had no other home for it. Pairwise disjointness holds in particular when $F_0\cap\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})=\emptyset$.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 7.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of S3270(1) and the Reed-Muller half of S3270(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Correct. $G_j$ is cut from $F_0$ by $c_j+1$ affine equations; disjoint non-zero indicators are independent in $\mathrm{RM}(c_{\max}+1,d_0)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
