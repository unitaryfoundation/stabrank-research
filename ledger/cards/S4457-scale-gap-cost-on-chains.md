---
id: S4457
aliases: [S4457]
kind: theorem
title: Tight configuration for the scale gap - on chains of sunflowers S4450 costs the diameter, order sqrt(s) bits, while B = 3s - 2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4450, S4451]
assumes: []
concludes: []
related: [S4452, S4394]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T02.md]
superseded_by:
tags: [barrier, scale-gap, full-support, chain, round39]
lean:
statement_sha: 6b3c97709ea1be85
---

## Statement

Let $\pi_k$ ($k\le L$) and $\pi_{k,l}$ ($k\le L$, $l\le q$) be real quadratic phases of the form $(-1)^{uv}$ on pairwise disjoint blocks, $w_k=\pi_1\cdots\pi_k$, $w_0=1$, and let $\Phi$ be the family $\{w_k\}_{0\le k\le L}\cup\{w_k\pi_{k,l}\}$ of size $s=1+L(q+1)$. Then $\mathcal B(\mathrm{span}\,\Phi)=3s-2$, but every application of S4450 to all of $\Phi$ with $\varepsilon<1$ has at most $2$ clusters and satisfies $e+\log_2\sum_i\Sigma_i\ge(L-3)/2$. For $L=q$ this is at least $\frac12\sqrt s-2$.

## Description

Rank distance on $\Phi$ is twice the tree distance, so every even rank up to about $2L$ occurs and no rank scale has a gap. If tree-adjacent phases lie in different clusters, the triangle inequality for rank gives $\varepsilon_{ii'}\ge\frac12$; so each cluster touches at most one other, and connectivity leaves at most two clusters. The larger cluster has rank diameter at least $L-3$, which forces $e+\log_2\Sigma\ge(L-3)/2$.

This is the answer to whether a scale-gap argument beats $\sqrt s$: by itself it does not, since it needs separation above the sum of cluster costs, and on chains separation is at most that sum plus $2$ at every scale. The chain is not a true obstruction: exact independence (S4451) gives $3s-2$. The next obstruction should be a chain whose blocks are not independent, because dimension is saturated.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 8, Theorem 8.1.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T02.md`): Minor. Needs $\mathbb E\pi=\pm\frac12$; repaired before sealing to phases $(-1)^{uv}$. The cluster and cost clauses stand.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
