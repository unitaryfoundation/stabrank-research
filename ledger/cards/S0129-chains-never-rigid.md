---
id: S0129
aliases: [S0129]
kind: proposition
title: halving-chain webs are coherent with atom count = piece count, hence never rigid, even when every pair is rigid
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0055, S0100, S0120, S0121, S0122, S0128]
related: [S0107, S0131, S0208]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: []
superseded_by:
tags: [exact, 2-adic, rigid, deep-chain, barrier]
statement_sha: 739f9f494bf23871
---

## Statement

Let $P_0,Q_1,P_1,\dots,Q_L,P_L$ be Clifford pieces with $Q_t\subseteq P_t$, $X_t:=P_{t-1}\cap P_t\subseteq Q_t$, and coefficients $g$ satisfying the local halving relations $g_{P_{t-1}}\tau_{P_{t-1}}+g_{P_t}\tau_{P_t}+g_{Q_t}\tau_{Q_t}=0$ on $X_t$, $g_{P_t}\tau_{P_t}+g_{Q_t}\tau_{Q_t}=0$ on $Q_t\setminus X_t$, with $v(g_{P_{t-1}})=v(g_{P_t})+2=v(g_{Q_t})+2$ (the mechanism of [[S0055]]). Then the phase ratios are constant on $X_t$ and on $Q_t\setminus X_t$, the family is coherent with $2L+1$ atoms, and its span contains the rays $\rho\mathbf 1_{X_t}$: it is never rigid. Nevertheless the supports and phases can be chosen (e.g. $X_t$ of codimension $2$ in $Q_t$, $\tau_{Q_t}=\tau_{P_t}(-1)^{1+(1+\ell_1)(1+\ell_2)}$) so that every pair is rigid ($k\ge3$ or disjoint of distinct dimensions), while the depth is still $2L$ for $2L+1$ pieces.

## Description

Kills the brief's candidate "modified deep chain with the extra rays removed": the $2$-adic hierarchy forces the ratios to be constant on the triple atoms (a valuation count), and then [[S0128]] applies with the intersections $X_t$ as flat atoms. Also shows pairwise rigidity does not imply rigidity in any dimension $\ge3$. Complements [[S0208]] (the chain is excluded by minimality) with a lattice reason (the chain's span contains its own target's blocks).

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Prop 4.5, Prop 4.7(1).

## History

- 2026-10-02 created and proved in round 25 by agent 02.
