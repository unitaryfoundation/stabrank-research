---
id: S1945
aliases: [S1945]
kind: question
title: Q - for dual hyperovals of non-translation o-polynomials (Segre, Lunelli-Sce, ...), is rho_2 of the union polynomial in e times q? in particular is rho_2(Im(s^6+s)) polynomial in e?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820, S1944]
related: [S1725, S1942, S1943, S1941, S0989]
proofs: []
referees: []
superseded_by:
tags: [question, 2-cover, dual-hyperoval, o-polynomial, shadow, round30]
statement_sha: 1bf258d61c393a50
---

## Statement

For an o-polynomial $f$ of $\mathbb F_q$, $q=2^e$, and a point $P_0$ of the hyperoval $H_f=\{(1,t,f(t))\}\cup\{(0,1,0),(0,0,1)\}$, let $U_{f,P_0}\subseteq\mathbb F_2^{2e}$ be the union of the dual-hyperoval exact 2-cover (the $q+1$ lines $P^\perp$, $P\in H_f\setminus\{P_0\}$, in the affine chart $\{P_0\cdot Q=1\}$; $K=q+1$, $n=2e$). Is there a polynomial $p$ with $\rho_2(\mathbf 1_{U_{f,P_0}})\le p(e)\,q$ for all $f,P_0$? Sub-question: for $e$ odd and $V_6=\{s^6+s:s\in\mathbb F_{2^e}\}\subseteq\mathbb F_2^e$, is $\rho_2(\mathbf 1_{V_6})\le p(e)$?

## Description

This is [[S1725]] restricted to the densest natural family ($G=K_{q+1}$, $\beta(G)=q^2/4$, every piece of degree $2^{\dim}$), where $K$ is exponential in $n$. For the regular and translation o-polynomials the answer is yes (columns are flats, $\pi(U)\le q$); for the regular one also by affine partner labels ([[S1942]]). For non-translation $f$ neither mechanism applies: no $\mathbb F_q$-parallel class has flat sections for Segre, Payne, Cherowitzo ($q=32$, $P_0=(1,0,0)$) and Lunelli-Sce ($q=16$, every $P_0$). For monomial $f=t^k$ and $P_0=(0,0,1)$, [[S1944]] gives $\rho_2(\mathbf 1_{V_k})\le\rho_2(\mathbf 1_U)\le1+(q-1)\rho_2(\mathbf 1_{V_k})$, so the sub-question implies the main one for Segre at that $P_0$; the converse fails (the column bound need not be tight). Data: $\rho_2(\mathbf 1_{V_6})=2,4,\ge5$ at $e=3,5,7$, and $\deg\mathbf 1_{V_6}=(e+1)/2$ for $e=3,\dots,13$, so the degree bound of [[S1943]](a) is useless here. A no to the main question refutes [[S1725]]'s shadow form, hence the linear division lemma at multiplicity $\le3$; by [[S1943]] it needs explicit flat-rank lower bounds $2^{(1+\delta)n/2}$, out of reach of the approximate-degree method unless an explicit function of $\mathbb F_2$-approximate degree $\ge(1+\delta)n/2$ is exhibited. A yes would be evidence for [[S1725]] in its hardest known instance.

## Evidence

`attacks/round30-structure/17-exact-2-covers.md` D2, D4, E1; `scripts/r30_17_hyper.py`, `r30_17_vset.py`, `r30_17_cols.py`, `r30_17_ub.py`.

## History

- 2026-10-10 created in round 30 by route 17.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
