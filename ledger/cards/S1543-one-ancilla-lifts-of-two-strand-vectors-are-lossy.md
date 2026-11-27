---
id: S1543
aliases: [S1543]
kind: theorem
title: one-ancilla lifts of every type are lossy for two-strand chain spans - chi(c) <= M-1 for every c in V with values in a two-class set
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0662, S0663, S0921, S1060, S1540]
assumes: []
concludes: []
related: [S1330, S1326, S1329, S1542, S1544, S1545, S1546]
proofs: [attacks/round29-depth/47-lossless-lifts.md]
referees: [attacks/round29-depth/50-referee-47.md]
superseded_by:
tags: [chain, contraction, lift, 0/1-target, rank-attaining, round29]
lean:
statement_sha: 9eb87916ad72558f
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with $L\ge1$ levels, $M=4L+2$. (1) If $L\ge2$ and $D\subset\mathbb Z[i]$ is a set whose nonzero elements lie in at most two classes of $\mathbb Z[i]\setminus0$ modulo $\mu_4$, then every $c\in V$ with all values in $D$ has $\chi(c)\le M-1$. (2) For every $L\ge1$ and $D\in\{\{0,1,2\},\{0,\pm1\},\{0,1,i,1+i\},\{0,1,-i,1-i\}\}$ the same holds. (3) Consequently no $0/1$ vector $\tilde t$ on $n+1$ qubits and no one-qubit stabilizer functional $\varphi$ give $\Phi_\varphi\tilde t=c$ with $c\in V$ and $\chi(c)=M$: one-ancilla lifts of any type ([[S1329]]: graph, $\sigma=2$, $\sigma=1\pm i$, doubled flats) onto vectors with rank-attaining span $V$ do not exist.

## Description

Answers [[S1330]] negatively for one ancilla, for every $L$ and every $c$ (deep or not, certified rank or not). By [[S1540]](1) a one-ancilla contraction of a $0/1$ vector is $\lambda(a+ub)$ with $\lambda,u\in\mu_4$, $a,b\in\{0,1\}$, i.e. it has values in $\lambda D_u$ (and $\lambda^{-1}c\in V$ has the same rank); for $\varphi=\lambda\delta_y$ the contraction is $\lambda$ times a $0/1$ slice, covered by $D_{-1}$ (or [[S0921]]). Proof of (1), a budget count with the flats of [[S1060]] Lemma 1.1: the root owns $4$ pieces and costs $\le3$ ($\gamma\mathbf 1_{G_0}+\sum_a(\alpha_a-\gamma)\mathbf 1_{F^0_a}$); a block $T^k_a$, $k\le L-2$, owns $2$ and costs $\le2$; the pair $(T^{L-1}_a,T^L_a)$ owns $3$. If the leaf values $h,n$ are both nonzero with $h/n\notin\mu_4$ (otherwise the leaf costs $\le1$ and the pair $\le3$), they lie in the two different classes, so every nonzero parent value shares the class of one leaf value; then either both parent cells carry the same value (parent costs $1$, leaf $2$) or a parent cell $G\in\{H^{L-1}_a,N^{L-1}_a\}$ has value $0$ or a value in the class of a leaf value $\ell$, and $p\mathbf 1_G+\ell\mathbf 1_{T^L_a}$ is one state on the flat $\mathrm{supp}B^{L-1}_a$ or $\mathrm{supp}\,\sigma^{L-1}_a$, plus the residual on one cell and the other parent cell: $\le3$. Total $\le M-1$. (2) at $L=1$: for $\{0,1,2\}$ and $D_{\pm i}$ the nonzero root differences $\alpha_a-\gamma\in D-D$ lie in the same two classes as $D$, so the root cell $F^0_a$ glues to the leaf through $\mathrm{supp}\,B^0_a$ (total $1+2+2=5$); for $\{0,\pm1\}$ every leaf already costs $\le1$. For $\{0,\pm1,\pm2\}$ the set $D-D$ contains $\pm3$, a third class, which is why (1) needs $L\ge2$. The two-ancilla functionals $(1,1,-1,-1)$ and $(1,i,-1,-i)$ also have two-class value sets, so (1) covers them for $L\ge2$. The four $\varphi$ on two ancillas with more classes are not covered, and there the value reduction fails ([[S1545]]).

## Evidence

- `attacks/round29-depth/47-lossless-lifts.md` Theorem 3.2 and its $L=1$ paragraph.
- Computed confirmation ([[S1545]]): all of $V\cap D^{\text{atoms}}$ for $D=\{0,1,2\},D_i$, $L=1,2,3$, $2$ or $3$ random chains each, explicit decompositions with $\le M-1$ ($\le M-3$ at $L=3$) terms.

## History

- 2026-10-10 created in round 29 by route 47.
- 2026-10-10 refereed Correct after fixes by round 29 route 50 (`attacks/round29-depth/50-referee-47.md` Section 3): value sets and classes of all one-ancilla functionals and of $(1,1,-1,-1)$, $(1,i,-1,-i)$, the budget count for $L\ge2$ and the $L=1$ paragraph re-derived; the bound holds for every atom-constant vector with values in $D$, membership in $V$ is not used. Description only: the $\delta_y$ functional, the leaf case wording, the $L=1$ case of $\{0,\pm1\}$ and why two-class sets need $L\ge2$. Statement unchanged. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
