---
id: S0164
aliases: [S0164]
kind: definition
title: valuation classes W_j and carries c_j of an exact decomposition
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041]
related: [S0160, S0100]
proofs: []
referees: []
superseded_by:
tags: [definition, exact, 2-adic]
statement_sha: 989281f654e68fd5
---

## Statement

For an exact decomposition $t=\sum_{l\le M}b_ls_l$ ($b_l\in\mathbb Q(i)$, $s_l$ Clifford pieces) of 2-adic depth $e\ge1$ put $g=\varpi^eb\in R^M$, $J_j=\{l:v(g_l)=j\}$, $W_j=\{l:v(g_l)\le j\}$ and, for $0\le j<e$, the carry $c_j=\varpi^{-(j+1)}\sum_{l\in W_j}g_ls_l$. (On the whole cube all pieces are included; off $U$ the same definitions apply to a solution $g$ of the off-$U$ system.)

## Description

The valuation filtration of a decomposition. Each $c_j$ is integral and $w_{W_j}=\sum_{W_j}b_ls_l=\varpi^{j+1-e}c_j$, so the sub-sums of the deepest classes are the carries up to scale; minimality (sub-sum form) is a statement about the ranks of the carries ([[S0165]]). A level $j$ with $J_j=\emptyset$ is called free ($c_j=c_{j-1}/\varpi$).

Referee note (round 28 route 05): the carries are integral iff $t$ is integral ($c_{e-1}=t-\sum_{v(b_l)\ge0}b_ls_l$, then downward induction on $c_{j-1}=\varpi c_j-\sum_{J_j}g'_ls_l$). The shadow statements of [[S0165]], [[S0173]], [[S0175]], [[S0176]] presuppose integral $t$, as in the setting of [[S0041]] ($t=\mathbf 1_{\Lambda_k}$).

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Def 3.0.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 integrality remark added by the referee of round 28 route 05 (definition unchanged).
