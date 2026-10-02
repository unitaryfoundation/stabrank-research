---
id: S0158
aliases: [S0158]
kind: proposition
title: the deep web meets the cone of every deep point, but cone-local exchange hypotheses cannot bound depth
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0054, S0142, S0150, S0151, S0153, S0203]
related: [S0057, S0209]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, barrier]
statement_sha: d4efb753c390c27e
---

## Statement

Let $B$ be an exchange-stable rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$, $T$ a threshold, $y\in\mathrm{Deep}_T$ ([[S0054]]), $C_y$ its upper cone and $W_y=\{l:A_l\cap C_y\ne\emptyset\}$. Then $\min_{l\in W_y}\big(v(b_l)+\dim(A_l\cap C_y)\big)\le0$, so the deep web $\{l:v(b_l)<0\}$ meets $C_y$ (with a piece of depth $\ge T-4$ if no low piece meets $C_y$). However, no hypothesis quantified only over sub-webs of $W_y$ bounds the depth of $B$: the sub-sums $w_{W'}$, $W'\subseteq W_y$, are not supported in $C_y$, minimality is silent on the induced decomposition of $\delta_y=\Pi_{C_y}\mathbf 1_{\Lambda_5}$, and the only cone-local consequence of exchange-stability is [[S0153]](5) for sub-webs of $W_y$.

## Description

Prop 4.2 of route 03, from route 06's cone reduction (Prop 4.1, Remarks 4.3–4.4) and [[S0153]]. It settles the brief's "which $W$ at a deep point" question negatively: the deep points certify that depth is present near every layer point, but the exchange hypothesis that implies the goal ([[S0155]]) must be global over the deep web, not local to cones.

## Evidence

`attacks/round25-exchange/03-compression.md` §4, Prop 4.2; `06-projections.md` §4.

## History

- 2026-10-02 created and proved in round 25 by agent 03.
