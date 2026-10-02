---
id: S0143
aliases: [S0143]
kind: proposition
title: generalised deep chains and Z-criterion sub-webs are absent from rank-attaining decompositions
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0055, S0140, S0141, S0142, S0203, S0204, S0208]
related: [S0057, S0056]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, barrier]
statement_sha: 63a8cd486ee10c9c
---

## Statement

Let $t=\sum_{l\le M}b_ls_l$ be rank-attaining, $W$ a sub-web and $\ell$ an affine functional with $\{\ell=0\}\supseteq\mathrm{supp}\,w_W$. Then none of the following occurs: (1) some $l\in W$ has $A_l\subseteq\{\ell=1\}$; (2) the restrictions $\{s_l|_{\{\ell=0\}}\}_{l\in W}$ are dependent; (3) $Z^\ell V_W=V_W$ with $\dim\Pi_{-Z^\ell}V_W>0$; (4) $|W|\ge2$ and some tail of $W$ (under any ordering) has sum proportional to a stabilizer state. Consequently the deep chain of [[S0055]] and every decoration of a piece by a chain is absent from every rank-attaining decomposition, for every length.

## Description

Prop 2.1 and Cor 2.4 of route 03; (1)–(3) are [[S0142]](c),(d) with $\Pi_{+Z^\ell}$ the restriction to the hyperplane, (4) is [[S0142]](b) applied to the tail. (3) is the general form of route 06's detection of the chain ([[S0208]]): invariance plus a vanishing projection. (2) is strictly sharper than (3) and needs no invariance, but unlike [[S0203]] it gives no depth bound after exchange. The upshot: chains are trivial for the exchange lemma; the content of [[S0057]] is in webs whose sums have full rank.

## Evidence

`attacks/round25-exchange/03-compression.md` §2.1.

## History

- 2026-10-02 created and proved in round 25 by agent 03.
