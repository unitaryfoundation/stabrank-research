---
id: S3978
aliases: [S3978]
kind: lemma
title: Deep pair lock on a phantom-reduced two-element core at depth e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S3970, S3971]
assumes: []
concludes: []
related: [S3161, S3985]
proofs: [attacks/round35-repair/W2-J-note.md#sec-4]
referees: [attacks/round37-referee/referee-R21.md]
superseded_by:
tags: [round35, Dicke, phantom-cluster, deep-pair, depth-threshold]
lean:
statement_sha: f7755b0a22e663b4
---

## Statement

In the $\varpi^3$-normalized setting of [[S2342]] with shallow cutoff $e_{\mathrm{sh}}\ge0$ and $H_{\mathrm{deep}}=\{l\in H:e_l\ge e_{\mathrm{sh}}+1\}$, let $T\subseteq H_{\mathrm{deep}}$ with $A_T\ne\emptyset$, and let $P_1,\dots,P_r$ be pairwise disjoint local phantom subclusters on $A_T$ ([[S3970]]) with $T\setminus\bigsqcup_{j=1}^rP_j=\{l_1,l_2\}$. If $\max(e_{l_1},e_{l_2})\ge e_{\mathrm{sh}}+3$ and $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, then $e_{l_1}=e_{l_2}$, $\tau_{l_1}+\tau_{l_2}=0$ on $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, and $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$.

## Description

Corrects the middle of [[S3161]](3), which omits the depth hypothesis that [[S2342]](2) requires. Referee R17's counterexample: $k=2$, $n=5$, $T_*=2$, $e_{\mathrm{sh}}=0$; two pieces $\varpi^{-1}$ on $A=\{x_5=0\}$ with phases $1$ and $(-1)^{x_1}$, a shallow piece on $A\cap\{x_1=0\}$ and the ten singletons. At $x=0$, $\tau_{l_1}+\tau_{l_2}=2$.

The last clause of S3161(3), "same component of $\widehat\Gamma_2^{\mathrm{deep}}$ gives disjointness from $\Delta_3$", gets no successor here. S2880(2) sums over all of $T_{\mathrm{deep}}(x)\cap\mathcal K$, so clusters $P_j$ phantom for the $c_l$ need not vanish in $r_{\mathrm{deep}}$; R17 rates this a gap, and no dependent uses it. The correct version uses residual deletion: [[S3985]].

No dependent uses this card yet.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 4; counterexample in `attacks/round35-repair/referee-R17.md`, S3161.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of the deep pair lock in S3161(3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R21.md`): Correct. Off $U$ only $T$ is active, S3971(3) gives two terms, strict valuations force equal depths, $\tau_{l_1}+\tau_{l_2}\in\varpi^3R$ forces $0$ by (F), then unit division. $l_1=l_2$ is vacuous. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
