---
id: S36780
aliases: [S36780]
kind: lemma
title: Lagrangian toolkit - delta is a pseudometric, dimension and block projection drop by at most delta, sigma plus e minus 1 <= delta <= sigma plus e, and one Pauli with two ones in B fixes t and any u_i with sum of (delta+1) at most p-2
status: refereed
priority: high
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36330, S36091, S34250]
assumes: []
concludes: []
related: [S35821, S36331, S36332, S36781]
proofs: [attacks/round55-beyond-linear/10-no-padding.md]
referees: [attacks/round55-beyond-linear/14-referee-10a.md, attacks/round55-beyond-linear/15-referee-10b.md]
superseded_by:
tags: [Lagrangian, Pauli-stabilizer, cluster, alignment, structure, second-layer]
lean:
statement_sha: 0bad0699956f64f4
---

## Statement

For stabilizer states $u$ on $n$ qubits let $A_u=a_u+V_u$ be the support, $d_u=\dim V_u$, $L_u\subseteq\mathbb F_2^{2n}$ the stabilizer group modulo phases and $\delta(u,w)=n-\dim(L_u\cap L_w)$. When $A_u\cap A_w\ne\emptyset$ put $\psi=w/u$ on $A_u\cap A_w$, $\iota_w(u)=\dim\{v\in V_u\cap V_w:\psi(x+v)=\psi(x)\ \forall x\in A_u\cap A_w\}$, $\sigma_w(u)=d_u-\iota_w(u)$, $e_w(u)=\dim(V_u+V_w)-d_u$. Then: (a) $\delta(x,z)\le\delta(x,y)+\delta(y,z)$; (b) $d_u\ge d_t-\delta(t,u)$ and $\dim\pi_I(V_u)\ge\dim\pi_I(V_t)-\delta(t,u)$ for every coordinate set $I$; (c) if $A_u\cap A_w\ne\emptyset$, then $\sigma_w(u)+e_w(u)-1\le\delta(u,w)\le\sigma_w(u)+e_w(u)$ and $e_w(u)\le\sigma_w(u)+d_w-d_u$; (d) if $B$ is a coordinate set, $p=\dim\pi_B(V_t)$, and $u_1,\dots,u_s$ are stabilizer states with $\sum_{i=1}^s(\delta(t,u_i)+1)\le p-2$, then some Hermitian Pauli operator $Q$ whose $X$-part has at least two ones in $B$ satisfies $Qt=t$ and $Qu_i=u_i$ for all $i$.

## Description

Toolkit for near clusters. (a): $L_x\cap L_y$, $L_y\cap L_z$ inside $L_y$. (b): $X(L_t\cap L_u)\subseteq V_t\cap V_u$ has codimension $\le\delta$ in $V_t$ (the $X$-map on $L_t$ has kernel of dimension $n-d_t$). (c): re-derives the formula $\delta(u,w)=d_u+e_w(u)-\dim\mathrm{rad}(w/u)$ of S36330 ($x\in V_u\cap V_w$ lifts to $L_u\cap L_w$ iff the multiplicative derivative of $w/u$ along $x$ is constant, and then the lifts form a coset of $(V_u+V_w)^\perp$), with $\iota\le\dim\mathrm{rad}\le\iota+1$; and $e_w(u)=d_w-\dim(V_u\cap V_w)\le d_w-\iota_w(u)$, the last clause of S36091 without the hypothesis $d_w\le d_u$. Consequences used: $\sigma_w(u)\le\delta(u,w)+1$, and $2\sigma_w(u)\ge\delta(u,w)-(d_w-d_u)$, so terms far from $u$ in the Lagrangian metric and not much larger than $u$ are unaligned with $u$. (d): the subgroup of $\mathrm{Stab}(t)$ fixing all $u_i$ has codimension $\le\sum(\delta_i+1)$ (each $u_i$ is an eigenvector of the preimage of $L_t\cap L_{u_i}$, with a $\pm1$ character), its $X$-parts have codimension $\le\sum(\delta_i+1)$ in $V_t$, and a 2-dimensional subspace of $\mathbb F_2^B$ has a vector of weight $\ge2$. With S35821 this is a move removing $s+1$ terms with two coordinates of $B$: the one-Pauli form of the cluster move S36330, containing the cokernel bound S36091 up to constants.

## Evidence

`attacks/round55-beyond-linear/10-no-padding.md`, Section 1.1 (Lemma 1).

## History

- 2026-11-22 created in round 55 by line 10.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/14-referee-10a.md, attacks/round55-beyond-linear/15-referee-10b.md (fixes listed there).
