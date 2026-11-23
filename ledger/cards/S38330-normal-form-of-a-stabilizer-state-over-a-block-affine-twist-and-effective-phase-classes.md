---
id: S38330
aliases: [S38330]
kind: lemma
title: normal form over a block - a stabilizer state on C u R is kappa sum_x i^a(x) |x> (x) U|tau(x)> with tau affine of rank r = C|R entanglement; paired with a functional it gives at most 2^r effective phase classes on the C-flat
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S38016, S2303]
assumes: []
concludes: []
related: [S38331, S38332, S38333]
proofs: [attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md]
referees: [attacks/round58-tower-growth/08-referee-03.md]
superseded_by:
tags: [stabilizer-state, twist, entanglement, slice, uncertainty, W-tower]
lean:
statement_sha: a0365ba69d683e3e
---

## Statement

Let $C$, $R$ be disjoint qubit sets, $|C|=m$, and $t$ a stabilizer state on $C\cup R$ with $P_t\subseteq\mathbb F_2^C$ the $C$-projection of its support and Schmidt rank $2^{r_t}$ across $C|R$. There are a Clifford $U_t$ on $R$, an affine map $\tau_t:P_t\to\mathbb F_2^R$ of rank $r_t$, a constant $\kappa_t\ne0$ and a $\mathbb Z_4$-valued quadratic function $a_t$ on $P_t$ with
$$t=\kappa_t\sum_{x\in P_t}i^{a_t(x)}|x\rangle_C\otimes U_t|\tau_t(x)\rangle_R .$$
Consequently: (a) for every vector $f$ on $R$, $x\mapsto\langle f|_Rt(x)$ equals $\kappa_t\mathbf 1_{P_t}(x)i^{a_t(x)}\langle f|U_t|\tau_t(x)\rangle$, a combination of at most $2^{r_t}$ functions $\mathbf 1_{P_t}i^{a_t}(-1)^{\xi\cdot\tau_t}$; (b) for a stabilizer state $b$ on $R$, $\langle b|_Rt$ is zero or one stabilizer state on $C$, supported on $P_t\cap\tau_t^{-1}(\Lambda)$ for an affine flat $\Lambda$, and a stabilizer function on $C$ with support of codimension $c$ is a combination of $2^c$ full-support $\mathbb Z_4$-quadratic phases; (c) $t=\sum_{\xi\in\mathbb F_2^{r_t}}e_{t,\xi}\otimes\psi_{t,\xi}$ with $e_{t,\xi}=\mathbf 1_{P_t}i^{a_t}(-1)^{\xi\cdot\tau_t}$ and $\psi_{t,\xi}$ stabilizer states on $R$; $r_t=0$ iff $t$ is a product.

## Description

The $x_C$-dependence of a term of a decomposition of $W_m\otimes\Psi$ ($C$ the new block): a quadratic phase on the flat $P_t$, and an affine Pauli twist $\tau_t$ on the $\Psi$-side whose rank is the entanglement of the term with the new block. Proof: by [[S38016]](a) all slices $\langle x|_Ct$ are eigenvectors of one Lagrangian on $R$, hence multiples of vectors of its eigenbasis $U_t|\lambda\rangle$; $(I\otimes U_t^\dagger)t$ is a stabilizer state with one nonzero amplitude per column $x\in P_t$, so its support is the graph of an affine map and its phase is quadratic on it; the operator rank $C\to R$ is $|\tau_t(P_t)|$. (b): composition of flats and quadratic phases with affine maps; $\mathbf 1_H=\frac12(1\pm(-1)^{h\cdot x})$. (c): Fourier expansion of $\mathbf 1[\tau=\lambda]$ on the image. This answers the brief's "what functions of $x_C$ arise": after pairing, quadratic phases on $P_t$ times pulled-back characters, at most $\sum_t2^{r_t}$ effective classes for a general functional, $K$ pieces worth $\sum_t2^{c_t}$ full phases for a stabilizer functional (input to [[S2303]](2) in S38333).

## Evidence

`attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md` §1.1 (Lemma N).

## History

- 2026-11-23 created in round 58 by line 03.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/08-referee-03.md (fixes listed there).
