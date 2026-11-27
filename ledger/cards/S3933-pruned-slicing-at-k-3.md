---
id: S3933
aliases: [S3933]
kind: theorem
title: Pruned slicing at k = 3 with cutoffs a_sharp+7 and a_sharp+10, and the conditional rank bound
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S3920, S3921, S3931]
assumes: []
concludes: []
related: [S3092, S0351, S2670]
proofs: [attacks/round35-repair/W2-H-note.md#sec-6]
referees: [attacks/round36-referee/referee-N83.md]
superseded_by:
tags: [shifted-cutoff, layer-slicing, k3, successor]
lean:
statement_sha: d492baeb3e882737
---

## Statement

Let $k=3$, $n\ge3$, $e_{\mathrm{cut}}\in\{0,2\}$, and let $T_*=T^\flat(3,e_{\mathrm{cut}})$ of S3920, that is $a_\#+7$ at $e_{\mathrm{cut}}=0$ and $a_\#+10$ at $e_{\mathrm{cut}}=2$. In the setting of S3920, for every admissible shift $d$, with $\mathcal E^{\mathrm{lo}}(d),\mathcal O(d)$ as in S3931,
$$\binom n3\le|L|\,D_3(T_*)+h_{\mathcal E^{\mathrm{lo}}(d)}(3)+h_{\mathcal O(d)}(3).$$
Consequently, if $h_{\mathcal E^{\mathrm{lo}}(d)}(3)+h_{\mathcal O(d)}(3)\le(1-\delta)\binom n3$ for some $\delta>0$, then the decomposition has at least $\delta\binom n3/D_3(T_*)$ pieces.

## Description

Successor of S3092, stating route 40 Theorem 11.3 with the threshold of S3931. For $n\ge5$, $a_\#=3$ and the cutoffs are $10$ and $13$.

What was wrong with S3092. CE-A at $k=3$ refutes clause 1. $\mathcal E_1^{\mathrm{pruned}}$ would be $e_{\mathrm{cut}}=-1$. It cites S2671, the $k=5$ card, for the cubic one, S2670. The carry degree 4 at depth 2 exceeds $k-1=2$, so the master card's degree hypothesis never holds at $k=3$, $e_{\mathrm{cut}}=0$.

What changed. S3931 has no degree hypothesis, so $k=3$ is an honest instance. The route's $D_3(a_2+7)=1+3(a_2+5)$ is replaced by $D_3$ of S0041. The route's "settling S0351, S0622, S0023" is conditional in the same way as in S3932.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3092.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N83.md`): Correct. $\lceil\frac32(e_{\mathrm{cut}}+5)\rceil=8,11$ gives $a_\#+7,a_\#+10$; display is S3931 at $T_*=T^\flat$; $T^\flat\ge k$ and no degree hypothesis at $k=3$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
