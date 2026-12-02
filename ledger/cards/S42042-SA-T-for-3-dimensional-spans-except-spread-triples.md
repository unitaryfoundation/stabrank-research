---
id: S42042
aliases: [S42042]
kind: theorem
title: SA_T for 3-dimensional stabilizer spans with a distance-1 pair or a common code of dimension at most 64
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-three-dim-spans
uses: [S0001, S0040, S41819, S42041]
related: [S41673, S42040, S4550]
proofs: [attacks/auto-S41673-three-dim-spans/01-three-dim.md]
referees: [attacks/auto-S41673-three-dim-spans/04-referee-S42042.md]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: 16c4668d73fe5ae6
---

## Statement

Let $F=\cos^2(\pi/8)$ and let $W=\mathrm{span}(s_1,s_2,s_3)$ for three linearly independent $n$-qubit stabilizer states. Suppose that (a) $W$ contains two stabilizer states $a,b$ with $|\langle a|b\rangle|^2=\frac12$, or (b) the signed intersection $G(s_1)\cap G(s_2)\cap G(s_3)$ of their stabilizer groups has rank at least $n-6$. Then
$$\mathrm{cap}_W(T^{\otimes n})\ <\ 3F^n .$$
Consequently a 3-dimensional counterexample to SA_T at $n=7$ consists of three stabilizer states whose groups have trivial signed intersection and no two of which have overlap of modulus $2^{-1/2}$.

## Description

Case (b) is [[S42041]] with $\xi^6<2.59<3$. Case (a): $C=\mathrm{span}(a,b)$ is a 2-dimensional stabilizer code inside $W$, and $W=C+\mathrm{span}(s)$ for a stabilizer state $s\in W\setminus C$. The projection of a stabilizer state onto a stabilizer code is a multiple $\mu s'$ of a stabilizer state $s'$ of the code (each factor $(I+g)/2$ of the code projector maps a stabilizer state to itself, to $0$, or to $2^{-1/2}$ times a stabilizer state). Taking $s''\in C$ the stabilizer state orthogonal to $s'$ gives the orthogonal decomposition $W=\mathrm{span}(s'')\oplus\mathrm{span}(s',s)$, so $\mathrm{cap}_W=|\langle s''|T^{\otimes n}\rangle|^2+\mathrm{cap}_{\mathrm{span}(s',s)}<F^n+2F^n$ by [[S41819]] (stabilizer fidelity $F^n$; the strict bound below $2F^n$ for every 2-dimensional stabilizer span is Theorem 1.2 of its proof file, while its Statement says $\le$).

The general principle: capture is additive over orthogonal sums, so SA_T for a span that splits orthogonally into stabilizer spans follows from SA_T for the pieces.

Open part (for [[S41673]]): triples with no common stabilizer beyond rank $n-7$ and no pair at distance 1. For them $d_{ij}+d_{ik}\ge7$ at every vertex, where $|\langle s_i|s_j\rangle|^2=2^{-d_{ij}}$ (or $0$) and $n-d_{ij}$ is the rank of $G(s_i)\cap G(s_j)$. The perturbative attempt and why it fails are in the pointer, Case III. Does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S41673-three-dim-spans/01-three-dim.md`, Lemma B, Case I, Case II and the summary. Heuristic search (`attacks/auto-S41673-three-dim-spans/sa_search.py`) at $7\le n\le10$: the largest ratio $\mathrm{cap}_W/(3F^n)$ found is $0.71$ to $0.80$, always at three product states from $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ (covered by [[S41670]]); with at most two such states, at most $0.73$. Gram conditioning of the open configurations: `attacks/auto-S41673-three-dim-spans/triples.py` (at $D=3$, triples with no distance-1 pair and no common stabilizer have smallest Gram eigenvalue down to $0.124$).

## History

- 2026-12-02 created by agent A (claim PR #16, ids S42040-S42079).
- 2026-12-02 refereed Correct (`attacks/auto-S41673-three-dim-spans/04-referee-S42042.md`); citation for strictness corrected to Theorem 1.2 of the S41819 proof, as the referee noted.
