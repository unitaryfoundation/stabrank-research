---
id: S38370
aliases: [S38370]
kind: theorem
title: code-tree barrier for every number of registers - every code tree for psi_1 x ... x psi_k has at least (prod chi(psi_b))^(log2 phi) terms, for all k; exponent log2(3)/2 for k <= 2 and log2(5)/3 for k <= 3; sharp uniformly in k
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S38090, S38222]
assumes: []
concludes: []
related: [S38093, S38371, S38190, S0319, S0622]
proofs: [attacks/round58-tower-growth/04-tower-adversary.md]
referees: [attacks/round58-tower-growth/06-referee-04.md]
superseded_by:
tags: [W-state, junk, code, product, barrier, upper-bound, tower]
lean:
statement_sha: a754cc90396922a4
---

## Statement

Let $\psi_1,\dots,\psi_k$ be nonzero vectors on disjoint registers, $f_b=\chi(\psi_b)$, and let nodes, pieces, leaves and code trees (registers fixed along the tree, leaves = tensor products of optimal decompositions of the $k$ factors) be as in [[S38222]], for codes $\mathcal C\le\mathbb F_2^k$ and any $k\ge1$. For $z\in(0,1)$ put $\beta_0(z)=1$ and $\beta_k(z)=\min_{\mathcal C\le\mathbb F_2^k}\big(|\mathcal C|z^k+\sum_{w\in\mathcal C^\perp\setminus0}z^{|w|}\big)$. If $\theta\in(0,1]$ and $\beta_{k'}(2^{-\theta})\ge1$ for every $k'\le k$, then every node satisfies $\sum_{\text{pieces}}\prod_b(\text{rank of the }b\text{-factor})^\theta\ge\prod_bf_b^\theta$, and every code tree has at least $(f_1\cdots f_k)^\theta$ terms. The hypothesis holds for $\theta=\log_2\varphi$ ($\varphi=\frac{1+\sqrt5}2$) and every $k$; for $\theta=\frac12\log_23$ when $k\le2$; and for $\theta=\frac13\log_25$ when $k\le3$. No $\theta>\log_2\varphi$ works for all $k$.

## Description

Extends the code-tree barrier [[S38222]] (stated for $k\le3$) to any number of registers, with the sharp uniform exponent $\log_2\varphi\approx0.694$, and reproves S38222(b),(c) by a different route (a check of that unrefereed card). Proof: normalise $f_b=1$; the triangle ranks $(p,n,j)$ of each register lie in the polytope $p+n,p+j,n+j\ge1$, capped at 1, and the node sum is concave in each register, so each register sits at a vertex; up to swapping $U_b,V_b$ the registers are of three types: balanced $(\frac12,\frac12,\frac12)$, "D" $(1,0,1)$, "Z" $(1,1,0)$. A Z register is removed by puncturing ($h\ge h'$, dual of punctured = shortened dual), a D register either has $e_b\in\mathcal C^\perp$ (then one junk piece already has weight 1) or is removed by shortening ($h=h'$). An all-balanced node has value $|\mathcal C|z^{k'}+\sum_{w\in\mathcal C^\perp\setminus0}z^{|w|}\ge\beta_{k'}(z)$; by MacWilliams $\sum_{w\in\mathcal C^\perp}z^{|w|}\ge(1+z)^{k'}/|\mathcal C|$, and AM–GM gives $\ge2(z(1+z))^{k'/2}-1=1$ at $z=1/\varphi$. The $k\le3$ exponents come from listing the subspaces of $\mathbb F_2^2,\mathbb F_2^3$ (minimum at the parity code). Induction over the tree finishes. Sharpness: the random-code trees of [[S38090]] give $\chi(W_3^{\otimes k})\le8\varphi^k$ with $f_b=2$.

Not covered: alphabets $\mathbb F_q$, $\mathbb Z_q$ ($q$-gons instead of triangles), non-product leaves (this would need supermultiplicativity of $\chi$ with exponent $\theta$, false for $T^{\otimes k}$ at $\theta=\log_2\varphi$ because $\chi(T^{\otimes k})\le4\cdot3^{k/4}$), terms entangled across registers, register changes by Cliffords.

## Evidence

`attacks/round58-tower-growth/04-tower-adversary.md`, Section 1.1 (Theorem A, Steps 1–5, (i)–(iii)).

## History

- 2026-11-23 created in round 58 by line 04 (tower adversary).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
