---
id: S47300
aliases: [S47300]
kind: theorem
title: Robust group R5 move on W products - a cluster of terms with a common stabilizer group of block X-dimension D >= 2 is removed with two coordinates at relative-error cost b/(b-2) times 1/(1-(D+1)2^(-D))
status: refereed
priority: normal
date: 2026-12-08
round: attacks/auto-S0046-robust-layer-capture
uses: [S0001, S0004, S0062, S35821]
assumes: []
concludes: []
related: [S0046, S37381, S37384, S37385, S37021]
proofs: [attacks/auto-S0046-robust-layer-capture/README.md#02-proof-s47300]
referees: [attacks/auto-S0046-robust-layer-capture/referees.md#03-referee-s47300]
superseded_by:
tags: [W-state, Dicke, capture, lower-bound, robust, NORM-BASED]
lean:
statement_sha: 23d8ec5f0b18e903
---

## Statement

Let $n=a+b$ with blocks $B_1,B_2$ of sizes $a\ge1$ and $b\ge3$. Let $\psi_{a,b}=\mathbf 1_{E_a}\otimes\mathbf 1_{E_b}$ be the unnormalised $W_a\otimes W_b$ ($E_c$ the unit vectors of a block), so $\|\psi_{a,b}\|^2=ab$.

Let $T$ be a finite list of stabilizer states, $u\in\mathrm{span}\,T$ and $v=\psi_{a,b}-u$. Let $N\subseteq T$, and let $H$ be a group of pairwise commuting Hermitian Paulis with $-I\notin H$ and $gw=w$ for all $g\in H$ and $w\in N$. Let $D$ be the dimension of the subspace of $\mathbb F_2^{B_2}$ formed by the $B_2$-coordinates of the $X$-parts of the elements of $H$. Suppose $D\ge2$, and put $\beta=(D+1)2^{-D}$.

Then there are two coordinates $p\ne q$ of $B_2$, a list $T'$ of at most $|T|-|N|$ stabilizer states on the other $n-2$ qubits, and $u'\in\mathrm{span}\,T'$ such that:
1. $\|\psi_{a,b-2}-u'\|^2\le\|v\|^2/(1-\beta)$, where $\psi_{a,b-2}$ is taken on the blocks $B_1$ and $B_2\setminus\{p,q\}$;
2. the relative error $\epsilon^2=\|v\|^2/(ab)$ becomes $\epsilon'^2=\|\psi_{a,b-2}-u'\|^2/(a(b-2))\le\epsilon^2\cdot\frac b{b-2}\cdot\frac1{1-\beta}$.

The same holds with the roles of $B_1$ and $B_2$ exchanged.

## Description

What it says. The R5 move [[S35821]] kills the terms fixed by one block Pauli with $X$-weight at least two in a block, at the cost of two coordinates. On exact decompositions this is free. On an approximant, applying one fixed Pauli can double the relative error, and a descent over $m$ stages would lose $2^{\Theta(m)}$. Averaging over a whole common stabilizer group of the killed terms, as [[S0062]] does for one term, removes this loss. The cost becomes $\frac b{b-2}(1-\beta)^{-1}$, where $\beta$ is the fraction of group elements whose $X$-part has fewer than two ones in the block.

Use. Over the $m/4$ stages $b=m,m-2,\dots,m/2$ of the descent of [[S37385]], the factors $\frac b{b-2}$ telescope to $2$. If every stage has $D\ge2\log_2m+2$, then $\beta\le1/m$ and the product of the $(1-\beta)^{-1}$ is at most $e^{1/2}$. So such a descent keeps the relative error below $1$ when it starts below $0.4$. The exact clusters of [[S37384]] come with a common group $G_N(u)$ whose block $X$-dimension is at least $\pi_u-\mathrm{cd}_u(N)$ by [[S37381]]. So raising their threshold from $2$ to $2\log_2m+2$ costs an additive $2\log_2m$ and does not change the exponent. The step this card does not supply is the existence of such clusters in an approximant: the closure lemma [[S37383]] needs an exact, zero-sum-free decomposition.

Proof sketch. $\sum_{g\in H}\|\Pi_gv\|^2=\frac{|H|}2(\|v\|^2-\|P_Hv\|^2)$ with $\Pi_g=\frac12(I-g)$. At most $\beta|H|$ elements have block $X$-weight at most one, so a good $g$ has $\|\Pi_gv\|^2\le\|v\|^2/(2(1-\beta))$. Take $p,q$ in its $X$-part and restrict to $x_p=x_q=0$:
- $\Pi_g$ kills $N$ and maps the other terms to stabilizer states or $0$;
- the target restricts to $\frac12\psi_{a,b-2}$, because $g\psi_{a,b}$ vanishes there;
- the first restriction keeps exactly half of $\|\Pi_gv\|^2$, because $\Pi_gv$ is $g$-antisymmetric.

NORM-BASED.

## Evidence

`attacks/auto-S0046-robust-layer-capture/README.md#02-proof-s47300` (Steps 1 to 5).

## History

- 2026-12-08 created by agent E (claim S0046, PR 215, run 122), status proved.
- 2026-12-08 refereed Correct by a fresh referee (`03-referee-S47300.md`), who checked every step by hand and the case $a=1$, $b=3$, $H=\{I,X_1X_2,X_2X_3,X_1X_3\}$. Remarks, none changing a claim:
  - the hypotheses "pairwise commuting" and $-I\notin H$ are not needed;
  - the final sentence ("roles exchanged") is to be read as the full swap, including $a\ge3$.
