---
id: S37141
aliases: [S37141]
kind: lemma
title: tensor products inherit the local law of ULL - T1 tensor T2 with T2 linearly independent is zero-sum free, distances add, and the law at u1 in T1 gives it at u1 tensor u2; the steep centre 1_B tensor 1_0 with an aligned ancestor at distance Delta satisfies it
status: proved
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S36780, S36660, S37020]
assumes: []
concludes: []
related: [S37024, S37140, S37142, S37025]
proofs: [attacks/round55-beyond-linear/20-referee-17.md]
referees: []
superseded_by:
tags: [W-state, product, Lagrangian-distance, tensor-product, test-case, second-layer]
lean:
statement_sha: 68bde976138bf1da
---

## Statement

Let $B$ be a set of coordinates of $\mathbb F_2^{n_1}$, $\phi_1:\mathbb F_2^{n_1}\to\mathbb C$ with $\phi_1(x)=0$ whenever $|x_B|\ge2$, and $(T_1,c)$ a decomposition of $\phi_1$ by stabilizer states with all $c_a\ne0$ and no nonempty zero-sum. Let $T_2$ be a linearly independent set of stabilizer states on $n_2$ qubits, $c'_b\ne0$, $\phi_2=\sum_{T_2}c'_bb$. Let $\delta$ be as in S36780, $\pi_v=\dim\pi_B(A_v)$, $\Lambda$ as in S36660, $B_T(v,\rho)=\{w\in T:\delta(v,w)\le\rho\}$.
(a) $T=\{a\otimes b\}$ with coefficients $c_ac'_b$ is a decomposition of $\phi_1\otimes\phi_2$ by $|T_1||T_2|$ stabilizer states, with no nonempty zero-sum, and $\phi_1\otimes\phi_2(x,y)=0$ whenever $|x_B|\ge2$; moreover $\delta(a\otimes b,a'\otimes b')=\delta(a,a')+\delta(b,b')$ and $\pi_{a\otimes b}=\pi_a$.
(b) Let $C\ge2$, $A\ge1$, $u_1\in T_1$, and suppose that for every real $r\ge A\Lambda(|T_1|)$ with $\pi_{u_1}\ge Cr|B_{T_1}(u_1,Cr)|$ some $v\in T_1$ has $r\le\delta(u_1,v)\le Cr$. Then for every $u_2\in T_2$ and every real $r\ge A\Lambda(|T_1||T_2|)$ with $\pi_{u_1\otimes u_2}\ge Cr|B_T(u_1\otimes u_2,Cr)|$ some $v\in T$ has $r\le\delta(u_1\otimes u_2,v)\le Cr$.
(c) If $n_1=|B|$, $\mathbf 1_{\mathbb F_2^B}\in T_1$, $\Delta\ge1$ and $T_2=\{\mathbf 1_{\mathbb F_2^\Delta},\mathbf 1_{\{0\}}\}$ (coefficients $1,-1$), then the hypothesis of (b) holds at $u_1=\mathbf 1_{\mathbb F_2^B}$ with $C=7$, $A=4$; so the law holds at $\mathbf 1_{\mathbb F_2^B}\otimes\mathbf 1_{\{0\}}$, a term of deficit $\Delta$ whose aligned ancestor $\mathbf 1_{\mathbb F_2^B}\otimes\mathbf 1_{\mathbb F_2^\Delta}$ lies at distance $\Delta$.

## Description

Products neither refute the conjecture ULL (S37024) nor create new cases: a product violation needs a factor violation. Proof. (a) Group a zero-sum $\sum_Sc_ac'_b\,a\otimes b=\sum_bc'_bx_b\otimes b$ by the second factor; linear independence of $T_2$ (apply dual functionals to the second factor) gives $x_b=\sum_{a:(a,b)\in S}c_aa=0$, so each slice is a zero-sum of $T_1$, hence empty. $L_{a\otimes b}=L_a\oplus L_b$, so intersections and $\delta$ add; $A_{a\otimes b}=A_a\times A_b$. (b) $B_T(u_1\otimes u_2,Cr)\supseteq B_{T_1}(u_1,Cr)\otimes\{u_2\}$, so the product budget implies the factor budget; $\Lambda$ is increasing; the factor's $v$ gives $v\otimes u_2$ at the same distance. (c) $\mathbf 1_{\mathbb F_2^B}$ has maximal dimension in $T_1$, so the proved part of S37024 (S37020(a) at a top term) gives the law for $r\ge2H_{|T_1|}+1$, and $2H_N+1\le4\Lambda(N)$. In (c) the target is $\eta\otimes\mathbf 1_{y\ne0}$: the T2 test configuration of line 17 in product form, with the steep centre in the open window of ULL, where ULL nevertheless holds by inheritance from a top term.

## Evidence

`attacks/round55-beyond-linear/20-referee-17.md`, Section 1.6, test (U1).

## History

- 2026-11-23 created in round 55 by referee 20 (of line 17).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
