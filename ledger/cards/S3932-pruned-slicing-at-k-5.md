---
id: S3932
aliases: [S3932]
kind: theorem
title: Pruned slicing at k = 5 with cutoffs a_sharp+12 and a_sharp+17, and the conditional rank bound
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S3920, S3921, S3931]
assumes: []
concludes: []
related: [S3091, S0045, S3645, S3646]
proofs: [attacks/round35-repair/W2-H-note.md#sec-6]
referees: [attacks/round36-referee/referee-N83.md]
superseded_by:
tags: [shifted-cutoff, layer-slicing, k5, successor]
lean:
statement_sha: de03b75fb517f1f1
---

## Statement

Let $k=5$, $n\ge5$, $e_{\mathrm{cut}}\in\{0,2\}$, and let $T_*=T^\flat(5,e_{\mathrm{cut}})$ of S3920, that is $a_\#+12$ at $e_{\mathrm{cut}}=0$ and $a_\#+17$ at $e_{\mathrm{cut}}=2$. In the setting of S3920, for every admissible shift $d$, with $\mathcal E^{\mathrm{lo}}(d),\mathcal O(d)$ as in S3931,
$$\binom n5\le|L|\,D_5(T_*)+h_{\mathcal E^{\mathrm{lo}}(d)}(5)+h_{\mathcal O(d)}(5).$$
Consequently, if $h_{\mathcal E^{\mathrm{lo}}(d)}(5)+h_{\mathcal O(d)}(5)\le(1-\delta)\binom n5$ for some $\delta>0$, then the decomposition has at least $\delta\binom n5/D_5(T_*)$ pieces.

## Description

Successor of S3091, stating route 40 Theorem 11.2 with the threshold of S3931. For $n\ge7$, $a_\#=5$ and the cutoffs are $17$ and $22$, so the conditional bound is $\Omega_\delta(n^5)$, with no logarithm.

What was wrong with S3091. CE-A at $k=5$ refutes clause 2. Clause 1's claim that each piece spans at most $D_5(T_*(0))$ is nowhere in the route. Its exclusion list repeats S3089's false pruning.

What changed. S3931 at $k=5$. The carry-degree clause is dropped: closure does not use it, and at depth 2 it is S2668(2). The route's $D_5(a_2+12)=O(\log^2n)$ used a $D_k$ that is false for subcubes; with S0041, $D_5(T_*)$ is a constant for large $n$. The route's "settling S0045, S0622, S0023" means only this: the hypothesis would have to hold for a rank-attaining decomposition of every large $n$. No card proves that.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3091.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N83.md`): Correct. $\lceil\frac52(e_{\mathrm{cut}}+5)\rceil=13,18$ gives $a_\#+12,a_\#+17$; display is S3931 at $T_*=T^\flat$; hypothesis gives $\delta\binom n5\le|L|D_5(T_*)$ and $M\ge|L|$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
