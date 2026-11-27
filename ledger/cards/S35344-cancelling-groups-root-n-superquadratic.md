---
id: S35344
aliases: [S35344]
kind: theorem
title: M-decompositions of delta_(n,3) split into cancelling groups of at most K terms have |T| >= binom(n,3)/(96 K^2); groups of n^(1/2-eps) terms force n^(2+2eps)/600
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S35343, S34554]
assumes: []
concludes: []
related: [S34731, S34730, S34732, S35211]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, third-layer, junk, class-theorem, group-lemma]
lean:
statement_sha: 7495e9efdfe67b82
---

## Statement

Let $E_n$ be as in [[S35343]] and let $\delta_{n,3}=\sum_{s\in T}c_ss$ hold on $\{x:|x|\equiv3\ (4)\}$ (an $M$-decomposition, [[S34554]]; in particular any decomposition), with $T=G_1\sqcup\dots\sqcup G_m$ and every $\sum_{s\in G_i}c_ss$ vanishing on $E_n$. Then $\binom n3\le96\sum_i|G_i|^3$. If every $|G_i|\le K$, then $|T|\ge\binom n3/(96K^2)$; in particular, if every $|G_i|\le n^{1/2-\epsilon}$ ($0<\epsilon\le\frac12$), then $|T|\ge n^{2+2\epsilon}/600$ for all large $n$.

## Description

Every triple $y$ has $\sum_if_{G_i}(y)=1$, so some $f_{G_i}(y)\ne0$; hence $\binom n3\le\sum_iN(|G_i|)\le96\sum_i|G_i|^3\le96K^2|T|$ by [[S35343]]. This is class (c) of round 52 line 68 ([[S34731]]) with polynomial constants: line 68 reached quadratic only for groups of size $\lesssim(\frac13-\epsilon)\log n/\log\log n$. The overlapping-groups variant improves the same way: $|T|\ge\binom n3/(96RK^2)$ if every term is used in at most $R$ groups. The general problem is one group of $|T|$ terms ([[S34732]]), where the bound is linear.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.3 (Corollary 1.5).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
