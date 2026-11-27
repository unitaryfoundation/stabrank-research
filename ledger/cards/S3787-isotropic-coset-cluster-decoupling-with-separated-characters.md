---
id: S3787
aliases: [S3787]
kind: proposition
title: Isotropic coset cluster decoupling when the cluster characters stay distinct on every coset
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S0424, S0425, S3785]
assumes: []
concludes: []
related: [S2461, S2466, S2904, S3224, S2164, S2262]
proofs: [attacks/round35-repair/W2-A-note.md#sec-6]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, isotropic-coset, cluster-decoupling]
lean:
statement_sha: 9586717da9cab4af
---

## Statement

Let $\tau_1,\dots,\tau_M$ be independent Clifford phases on $A\cong\mathbb F_2^d$ as in S3785, $V$ their span, and $U\le\mathbb F_2^d$ with $B_l|_{U\times U}=0$ for all $l$. For a coset $C=x_C+U$ put $\chi_{l,C}(z)=(-1)^{B_l(x_C,z)}\tau_l(z)$, a $\pm1$-valued character of $U$ with $\tau_l(x_C+z)=\tau_l(x_C)\chi_{l,C}(z)$. Let $[M]=\bigsqcup_{\alpha=1}^sI_\alpha$ be a partition such that:

(H) on every coset $C$, $\chi_{l,C}=\chi_{l',C}$ when $l,l'$ lie in one class and $\chi_{l,C}\ne\chi_{l',C}$ when they do not.

With $e_U=2\lceil\log_2s\rceil$ and $V_\alpha=\mathrm{span}(\tau_l:l\in I_\alpha)$: for every $t=\sum c_l\tau_l\in L_V$ and every $\alpha$, $\varpi^{e_U}\sum_{l\in I_\alpha}c_l\tau_l\in R^A$. Hence
$$a_{\max}(V)\le e_U+\max_\alpha a_{\max}(V_\alpha),\qquad e_B(V)\le e_U+\max_\alpha e_{B_\alpha}(V_\alpha),\ \ B_\alpha=\{\tau_l:l\in I_\alpha\}.$$
In particular, if $s\le2$ and all $|I_\alpha|\le4$, then $a_{\max}(V)\le6$.

## Description

Successor of S2461 and S2466(3). What was wrong with the root: hypothesis $U\le\mathrm{rad}(B_l-B_{l'})$ within clusters keeps each cluster on one character, but it does not keep different clusters apart. R02's example ($d=3$, $M=4$) has clusters $\{1,2\},\{3,4\}$ that merge on another coset; the display of S2461(2) fails there and $e_B(V)=4>3$. So (H) is added. The cluster-sum bound on one fixed coset (S2461(1)) is the first step of the proof and is correct.

The last sentence is the corrected S2466(3), with S0425 for clusters of size at most 4. The branch $s=1$, $|I_1|\le6$ of the root is S2465 and is not claimed.

Whether the $a_{\max}$ inequality of S2461(2) survives without (H) is open: R02's example does not refute it, and no proof is known.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 6.
- `attacks/round35-repair/referee-R02.md`, S2461, S2466.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2461, S2466(3).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. (H) gives one character per class on each coset; S0424 on $U$ (rechecked by a subgroup-averaging argument) gives $\varpi^{e_U}t_\alpha(x_C)\in R$; a sign moves it along the coset. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
