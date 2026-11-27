---
id: S0175
aliases: [S0175]
kind: proposition
title: shadow identity: the layer mod varpi is the depth-0 flats plus the top carry; cheap decompositions have a top carry of shadow rank Omega((n/log n)^5)
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0060, S0164, S4212]
related: [S0053, S0061]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md]
superseded_by:
tags: [exact, 2-adic, F2-shadow, Dicke]
statement_sha: 06c5a76ebc5d785b
---

## Statement

For an exact decomposition $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ of depth $e\ge1$ with depth-$0$ class $J_e=\{l:v(b_l)=0\}$, $M_0=|J_e|$, and top carry $c_{e-1}=\varpi^{-e}\sum_{v(b_l)<0}\varpi^eb_ls_l$ ([[S0164]]): over $\mathbb F_2$, $\mathbf 1_{\Lambda_k}=\sum_{l\in J_e}\mathbf 1_{A_l}+\bar c_{e-1}$. Hence $\rho_2(\bar c_{e-1})\ge\rho_2(\mathbf 1_{\Lambda_k})-M_0$; the depth-$0$ pieces alone represent the layer mod $\varpi$ iff $\bar c_{e-1}$ lies in the $\mathbb F_2$-span of their indicators, which is impossible when $M_0<\rho_2(\mathbf 1_{\Lambda_k})$; and for $k=5$, $M\le n^{2+\epsilon}$: $\rho_2(\bar c_{e-1})\ge\rho_2(\mathbf 1_{\Lambda_5})-M=\Omega((n/\log n)^5)$, so the deep web is nonempty and its top carry is an $\mathbb F_2$-function of shadow rank $\Omega((n/\log n)^5)$ produced by at most $n^{2+\epsilon}$ pieces.

## Description

Prop 10.11(1) combined with the $\mathbb F_2$ shadow theorem [[S0060]]: at depth $0$ the shadow is a representation ($M\ge\rho_2$), at depth $e\ge1$ it is a dependence plus a carry, and the carry must absorb almost all of the shadow rank. This quantifies "the layer is invisible mod $\varpi^e$" and is a shadow (not closure) proof that cheap decompositions are deep.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 5.1, Prop 5.2(1), Cor 5.4.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 refereed Correct, round 28 route 05.
- 2026-10-31 Edge S0165 re-pointed to S4212: integrality of carries and the top-carry identity, now sealed there; see attacks/round36-referee/Y5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
