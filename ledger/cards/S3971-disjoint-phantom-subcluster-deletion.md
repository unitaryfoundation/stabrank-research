---
id: S3971
aliases: [S3971]
kind: lemma
title: Disjoint phantom subcluster deletion on a subflat of an intersection flat
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S3970]
assumes: []
concludes: []
related: [S3160, S2622]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-12]
referees: [attacks/round36-referee/referee-N17.md]
superseded_by:
tags: [round35, dicke, phantom-cluster, deletion]
lean:
statement_sha: 531f7d36178d8e25
---

## Statement

In the setting of [[S3970]]:

1. Every global phantom cluster $P\subseteq T$ is a local phantom subcluster on $F$.
2. Every local phantom subcluster $P$ on $F$ has $|P|\ge2$ and $\rho_P(F)\le|P|-1$.
3. For pairwise disjoint local phantom subclusters $P_1,\dots,P_r$ on $F$, $g_T^H(x)=g_{T_{\mathrm{red}}}^H(x)$ for all $x\in F$, and $|T_{\mathrm{red}}|=|T|-\sum_{j=1}^r|P_j|\le|T|-2r$.

## Description

Clause (1) of [[S3160]], which was true. (1) holds because $F\subseteq A_T\subseteq A_P$. (2): a singleton does not vanish since $c_l\ne0$ and $|\tau_l|=1$, and $\sum_{l\in P}c_l\tau_l|_F=0$ is a non-trivial relation. (3): subtract the sums.

This is what S3381-S3383 need for their parenthesis "or phantom-reduced core", and what S3385, S3387 mean by $T_{\mathrm{red}}$.

## Evidence

Route 44 Theorem 1.2(1) and its proof. Checked by referee R17.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of S3160(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N17.md`): Correct. $F\subseteq A_T\subseteq A_P$; a singleton cannot vanish since $c_l\ne0$, $|\tau_l|=1$; subtract the sums. $T_{\mathrm{red}}=\emptyset$ is covered by $g_\emptyset^H:=0$. |
