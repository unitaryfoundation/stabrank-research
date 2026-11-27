---
id: S36333
aliases: [S36333]
kind: conjecture
title: CL_opt - optimal decompositions of W_a (x) W_b with b at least |T|^(1/2+eps) contain a term whose Lagrangian ball profile kappa_r exceeds R (r+1) at some scale r up to a/2
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S36330]
assumes: []
concludes: []
related: [S36334, S36332, S36331, S36094, S36093, S36173, S0339, S1125]
proofs: []
referees: []
superseded_by:
tags: [W-state, product, Lagrangian, optimal-decomposition, rate, second-layer, open]
lean:
statement_sha: 70e9320c68010641
---

## Statement

Let $\delta$ and $\kappa_r$ be as in [[S36330]]. There are $R>1$, $\epsilon\in(0,\frac12)$ and $E_0\ge1$ such that for all $a\ge b\ge1$ and every decomposition $\sum_{u\in T}c_uu=W_a\otimes W_b$ with $|T|=\chi(W_a\otimes W_b)$ and $b\ge\max(E_0,|T|^{1/2+\epsilon})$, there are $t\in T$ and an integer $r$ with $1\le r\le\min\big(\dim\pi_{B_1}(A_t),\lfloor a/2\rfloor\big)-1$ ($B_1$ the block of size $a$) and $\kappa_r(t)\ge R(r+1)$.

## Description

The residual of gaps G1 and G2 of line 10 after [[S36330]]-[[S36332]]: near cancelling families are closed ([[S36331]]), Lagrangian-dense far families are caught by the cluster move centred at a far piece (the layer-1 web), and what is left is configurations in which every high-dimensional term is Lagrangian-isolated up to a factor $1+o(1)$ at every scale. [[S36332]](b) proves isolation up to an additive $X+O(\sqrt{m\log m})$ for decompositions at slope one; CL$_{\rm opt}$ says this cannot be tight up to the factor $R$. It implies $\liminf\gamma(m,m)/m\ge2R$ and $\liminf\chi(D^n_2)/n\ge R$ ([[S36334]]).

Restatement check. Not implied by any lower bound on $\gamma$ (those say nothing about the Lagrangian profile; [[S36332]] bounds $\kappa_r$ only from above). Vacuous wherever $\gamma(a,b)>b^{2/(1+2\epsilon)}$ for $a\ge b\ge E_0$, e.g. under [[S0339]]: like [[S36094]] (BM$_{\rm opt}$) and Q12 of line 12 it sits between slope above one and near-quadratic bounds. A special case of Q12 for optimal decompositions (it names $H\subseteq\mathrm{Stab}(t)$); incomparable with BM$_{\rm opt}$ (one Pauli fixing many terms versus many terms each hit by some element of a rank-$r$ group). One-face analogue false (lifted triple [[S35970]]); layer-1 analogue false for optimal decompositions ([[S36332]](a)), as it must be. Monotone in $T$.

## Evidence

`attacks/round54-second-layer/17-rate-above-one.md`, Sections 1.6 and 2.

## History

- 2026-11-22 created in round 54 by line 17.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
