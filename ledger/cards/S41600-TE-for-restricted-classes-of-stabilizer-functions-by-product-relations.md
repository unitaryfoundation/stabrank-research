---
id: S41600
aliases: [S41600]
kind: theorem
title: TE for restricted classes - spans of fewer than exponentially many stabilizer functions with small supports, low diagonal-free phase rank, many disjoint local stabilizers or many tensor factors stay at sup distance sin(pi/8)^m from tau_m
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001]
related: [S41583, S41585, S41604, S41605, S41606, S41670, S0300]
proofs: [attacks/round64-spectral-point/10-short-relations.md]
referees: [attacks/round64-spectral-point/32-referee-lines-10-11.md]
superseded_by:
tags: [T-state, approximate-rank, lower-bound, product-relations, restricted-class, round64]
lean:
statement_sha: 9a14f8c81b6b4ab0
---

## Statement

Notation. $\zeta=e^{i\pi/4}$ and $\tau_m(x)=\zeta^{|x|}$ on $\mathbb F_2^m$ (so $T^{\otimes m}=2^{-m/2}\tau_m$). A *stabilizer function* on $\mathbb F_2^m$ is the unnormalised amplitude function of a stabilizer state ([[S0001]]): $1_A\,i^{q}$ with $A$ an affine subspace and, in affine coordinates $t$ on $A$, $q(t)=c+\sum_ja_jt_j+2\sum_{j<k}b_{jk}t_jt_k$ with $c,a_j\in\mathbb Z_4$, $b_{jk}\in\mathbb F_2$. For a full-support stabilizer function, with $b$ the symmetric zero-diagonal matrix $(b_{jk})$ over $\mathbb F_2$, the *diagonal-free phase rank* is $\mathrm{rk}_\Delta(s)=\min_{y\in\mathbb F_2^m}\mathrm{rank}_{\mathbb F_2}(b+\mathrm{diag}(y))$. Pauli operators act by $(X_jf)(x)=f(x+e_j)$, $(Z_jf)(x)=(-1)^{x_j}f(x)$.

Let $s_1,\dots,s_R$ be stabilizer functions on $\mathbb F_2^m$ with span $W$. In each of the following cases $\tau_m\notin W$, and $\|g-\tau_m\|_\infty\ge\sin(\pi/8)^m>2^{-1.39m}$ for every $g\in W$ (in case 1 even $\|g-\tau_m\|_\infty\ge1$):

1. every $s_i$ has support of dimension at most $(1-\gamma)m$, and $R<2^{\gamma m}$;
2. every $s_i$ has full support and $\mathrm{rk}_\Delta(s_i)\le r$, and $R<2^{-r}(4/3)^m$;
3. every $s_i$ is fixed by $t$ signed Pauli operators of weight at most $w$ with pairwise disjoint supports (the operators may depend on $i$), and $R<(1-\frac1{2\cdot3^w})^{-t}$;
4. every $s_i$ is a tensor product of at least $t$ stabilizer functions (the partition of the coordinates may depend on $i$), and $R<(6/5)^t$.

## Description

What it says. For these classes the conjecture TE ([[S41583]]) holds, together with exact non-membership, and without assuming $c_T>0$ ([[S0300]]): item 2 for $\mathrm{rk}_\Delta\le\rho m$, $\rho<\log_2\frac43\approx0.415$, with $c'=\log_2\frac43-\rho$; item 3 for $t=\gamma m$ with $c'=\gamma/(2\cdot3^w\ln2)$. The bound is in the sup norm for unnormalised functions (relative pointwise error); for unit vectors in $\ell_2$ it reads distance at least $2^{-1.89m}$, so "$B=1.39$" in the pointer is $B=1.89$ in the convention of [[S41583]] (referee).

Proof. The certificate is a tensor product $\lambda=\bigotimes_j\lambda_j$ of single-qubit stabilizer functionals $\lambda_j\in\{(1,0),(0,1),(i^a,-1)\}$, each of which kills exactly one of the six single-qubit stabilizer functions. If $\lambda$ kills every $s_i$ (bilinear pairing), Holder gives $\|g-\tau_m\|_\infty\ge|\langle\lambda,\tau_m\rangle|/\|\lambda\|_1$, and for a product functional the pairing with $\tau_m=\tau_1^{\otimes m}$ is a product whose factors divided by $\|\lambda_j\|_1$ are $1$, $\sin\frac\pi8$ or $\cos\frac\pi8$: never zero, so product relations are automatically unbalanced. A killing $\lambda$ exists by a union bound over the probabilities that a random product functional does not kill $s_i$: at most $\prod_l(1-\frac1{2\cdot3^{w_l}})$ for disjoint Pauli stabilizers of weights $w_l$ (Lemma 2.1), $(5/6)^t$ for $t$ tensor factors (Lemma 2.2), and $\mathbb E_y2^{-\mathrm{corank}(b+\mathrm{diag}(y))}\le2^{\mathrm{rk}_\Delta}(3/4)^m$ for full support with the factors $(i^a,-1)$ only, a Gauss-sum computation (Lemma 2.3). Item 1 is a counting of support points.

Mixtures (item 5 of the pointer): items 2 (with $(6/5)^m$ in place of $(4/3)^m$), 3 and 4 may be mixed in one family; the conclusion holds when the sum of the bounds $2^{r_i}(5/6)^m$, $\prod_l(1-\frac1{2\cdot3^{w_l}})$, $(5/6)^{t_i}$ is below 1.

Who is in the classes: product stabilizer functions ($R<(6/5)^m$, or $(4/3)^m$ at full support); graph states of bounded degree and outputs of Clifford circuits of bounded depth (item 3); full-support functions whose quadratic part depends on at most $\rho m$ linear forms, including complete-graph states ($\mathrm{rk}_\Delta=1$) and all symmetric phases (item 2).

Limits. Not reached: full-support functions with $\mathrm{rk}_\Delta$ close to $m$, random stabilizer states. This is a limit of the method (pointer, Propositions 4.2 and 4.3, refereed Correct, not carded): for every distribution on single stabilizer functionals some stabilizer function survives with probability at least $\prod_{k\le m}(1+2^{-k})^{-1}\ge e^{-1}$, and for $R\ge m^2+3m+4$ there are families killed by no single stabilizer functional. For general families relations must be integer combinations of several functionals, the pairing with $\tau_m$ can then cancel, and the general bounds are sharp ([[S41605]], [[S41606]]); what remains in general is [[S41604]].

## Evidence

`attacks/round64-spectral-point/10-short-relations.md`, Sections 1 to 4 (Lemmas 1.1, 1.2, Theorem 1.3, Lemmas 2.1 to 2.3, Theorem 3.1; hand checks at $m=1,2$).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/10-short-relations.md` (round 64, wave 2; Theorem 3.1 in one card under the first of its proposed ids S41600 to S41602). Referee `attacks/round64-spectral-point/32-referee-lines-10-11.md`, claim A1: Correct for all five items and the lemmas, with one-, two- and three-qubit tests, several with equality. The referee's note on the convention for $B$ is recorded in the Description. Novelty unchecked; the random-restriction mechanism is standard and lower bounds for product stabilizer decompositions are known.
