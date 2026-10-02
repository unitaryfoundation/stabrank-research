---
id: S0200
aliases: [S0200]
kind: definition
title: termwise Pauli projection, induced decomposition, sub-web, P-invariant sub-web
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041]
related: [S0003, S0031]
proofs: []
referees: []
superseded_by:
tags: [definition, exact, projection, 2-adic]
statement_sha: 0da32074d7a56796
---

## Statement

Let $t=\sum_{l\le M}b_ls_l$ be a decomposition into Clifford pieces $s_l=\tau_l\mathbf 1_{A_l}$ ($\tau_l$ $\mu_4$-valued, $b_l\in\mathbb Q(i)$) with span $V=\mathrm{span}\{s_l\}$, and let $P$ be a Hermitian Pauli with $\Pi_{\pm P}=\frac12(I\pm P)$. The **induced decomposition** of $\Pi_{\pm P}t$ is $\sum_lb_l\,\Pi_{\pm P}s_l$ with the zero terms dropped; a piece is **killed** by $\Pi_{\pm P}$ if $Ps_l=\mp s_l$ and **fixed** if $Ps_l=\pm s_l$. A **sub-web** is $W\subseteq[M]$ with sum $w_W=\sum_{l\in W}b_ls_l$ and span $V_W$; it is **$P$-invariant** if $PV_W=V_W$. For a rank-attaining decomposition, $e^{\min}(t)$ denotes the least depth (in the sense of [[S0041]]) over all rank-attaining decompositions of $t$.

## Description

Vocabulary for round 25 route 06: the termwise action of Pauli projectors on a stabilizer decomposition, used to transfer minimality (rank-attainment) from $t$ to its projections. Minimality in sub-sum form says $\chi(w_W)=|W|$ for every sub-web.

## Evidence

`attacks/round25-exchange/06-projections.md` §0–§1.

## History

- 2026-10-02 created in round 25 by agent 06.
