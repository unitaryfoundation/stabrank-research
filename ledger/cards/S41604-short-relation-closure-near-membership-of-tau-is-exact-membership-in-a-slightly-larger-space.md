---
id: S41604
aliases: [S41604]
kind: proposition
title: short-relation closure - relations of sup-norm at most K span the annihilator up to codimension R log N / (2 log K), so a 2^(-2(1+beta)m-1)-approximation of tau_m in W forces tau_m into a space of dimension at most (1 + 1/(2 beta)) R
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S41585]
related: [S41583, S41600, S41605, S41606, S41579]
proofs: [attacks/round64-spectral-point/10-short-relations.md]
referees: [attacks/round64-spectral-point/32-referee-lines-10-11.md]
superseded_by:
tags: [T-state, approximate-rank, relation-lattice, siegel-lemma, literature-input, round64]
lean:
statement_sha: bc1833f8a3f4af3e
---

## Statement

Let $X$ be a set of $N\ge2$ points, $s_1,\dots,s_R:X\to\{0,\pm1,\pm i\}$, $W$ their span, and $W^\perp=\{\lambda\in\mathbb C^X:\sum_x\lambda_xs_i(x)=0\ \forall i\}$ (bilinear pairing, no conjugation). A *relation* is a $\lambda\in W^\perp\cap\mathbb Z[i]^X$, and $\|\lambda\|_\infty=\max_x\max(|\mathrm{Re}\,\lambda_x|,|\mathrm{Im}\,\lambda_x|)$. For $K>1$ let $S_K\subseteq W^\perp$ be the complex span of the relations with $\|\lambda\|_\infty\le K$. Then
$$\dim_{\mathbb C}\big(W^\perp/S_K\big)\ \le\ \frac{R\log_2N}{2\log_2K}.$$
Consequently, for $X=\mathbb F_2^m$, $\beta>0$, $K=2^{\beta m}$, $\tau_m(x)=\zeta^{|x|}$ ($\zeta=e^{i\pi/4}$) and the *short-relation closure* $\widetilde W_\beta=\{f:\sum_x\lambda_xf(x)=0\ \forall\lambda\in S_K\}\supseteq W$:

1. $\dim\widetilde W_\beta\le(1+\frac1{2\beta})R$;
2. if some $g\in W$ has $\|g-\tau_m\|_\infty<2^{-2(1+\beta)m-1}$, then $\tau_m\in\widetilde W_\beta$.

## Description

What it says. All but $R/(2\beta)$ complex dimensions of the relation lattice of $R$ functions on the cube are spanned by relations of sup-norm $2^{\beta m}$ (so of $\ell_1$-norm at most $\sqrt2\,2^{(1+\beta)m}$), and an approximation of $\tau_m$ at error $2^{-O(m)}$ is exact membership in an enlargement of $W$ by at most $R/(2\beta)$ dimensions. No stabilizer structure is used.

The implication for TE (one direction only). If, for some $\beta$ and $c'$, $\tau_m\notin\widetilde W_\beta$ for every span $W$ of $R<2^{c'm}$ stabilizer functions on $\mathbb F_2^m$, then the conjecture [[S41583]] holds, with sup-norm error $2^{-2(1+\beta)m-1}$. The converse is not proved, and without the size hypothesis $R<2^{c'm}$ it is false: for the family of [[S41605]], $S_K=0$ for $K<3^n$, so $\widetilde W_\beta$ is everything, while $\tau_d$ is at sup distance of order 1 from $W$. The pointer's sentence "TE is the statement $\tau_m\notin\widetilde W_\beta$" and its proposed question card S41607 ("equivalent to S41583") overstate this; the referee asked for "implies".

Proof. Identify $\mathbb Z[i]^X$ with $\mathbb Z^{2N}$; the conditions are $2R$ integer equations with coefficients in $\{0,\pm1\}$, at most $N$ nonzero each. The Bombieri-Vaaler form of Siegel's lemma gives a full set of linearly independent integer solutions with $\prod_l\|x_l\|_\infty\le\sqrt{\det AA^T}\le N^R$ (Hadamard), so fewer than $R\log_2N/\log_2K$ of them exceed $K$; the complex span of the others has complex codimension half the real one. Item 2: a relation with $\|\lambda\|_1\le\sqrt2\,2^{(1+\beta)m}$ and nonzero pairing with $\tau_m$ forces error at least $\|\lambda\|_1^{-2}$ by the Galois bound of [[S41585]]; so every generator of $S_K$ kills $\tau_m$.

Literature input: Bombieri and Vaaler, On Siegel's lemma (Invent. Math. 1983), Theorem 1, in the form above; what matters is that the bound has no factor growing with the number of unknowns. The referee confirms the quotation from memory and gives an elementary pigeonhole-and-peeling proof of the same statement with $\frac1\beta$ in place of $\frac1{2\beta}$, namely $\dim\widetilde W_\beta\le(1+\frac1\beta+\frac2{\beta m})R$ (referee report, A3.3). So only the factor 2 depends on the literature.

Further properties. $\widetilde W_\beta$ is defined over $\mathbb Q(i)$ and invariant under every symmetry of $W$ that permutes the points and multiplies by units (coordinate permutations, the maps $f(x)\mapsto i^{|x\wedge b|}f(x+b)$).

Limits. The content of the closure is not controlled: $\widetilde W_\beta$ need not be spanned by few stabilizer functions, so $c_T>0$ says nothing about it, and $\widetilde W_\beta\ne W$ happens with $R=O(m)$ ([[S41605]]). Using the symmetries of $\widetilde W_\beta$ is the twirl dead end again. Open (pointer): whether $\widetilde W_\beta=W$ for full-support families.

## Evidence

`attacks/round64-spectral-point/10-short-relations.md`, Section 5 (Proposition 5.1, Corollary 5.2, Lemma 5.3) and Section 7, route (2). Elementary proof: `attacks/round64-spectral-point/32-referee-lines-10-11.md`, Section A3.3.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/10-short-relations.md` (round 64, wave 2, proposed id kept; Proposition 5.1 and Corollary 5.2). Referee `attacks/round64-spectral-point/32-referee-lines-10-11.md`, claim A3: Correct; the Bombieri-Vaaler statement is quoted correctly to the best of the referee's memory, and its constant is not needed for anything later. As the referee's point 2 requires, the relation to [[S41583]] is worded as an implication, not an equivalence. The Statement requires $K>1$ (the pointer writes $K\ge1$, where the bound is void). Novelty unchecked.
