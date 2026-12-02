---
id: S42043
aliases: [S42043]
kind: theorem
title: SA_T for spans of product stabilizer states whose letters at each qubit form a singleton, the top pair, the bottom pair or an orthogonal pair
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-product-spans
uses: [S0001, S0040]
related: [S41673, S41670, S41819, S42044]
proofs: [attacks/auto-S41673-product-spans/01-product-spans.md]
referees: [attacks/auto-S41673-product-spans/02-referee-S42043.md]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification, product-states]
lean:
statement_sha: 2718bf2aae5120d4
---

## Statement

Let $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$ and $F=\cos^2(\pi/8)$. Let $S$ be a set of $R$ product stabilizer states $|A\rangle=\bigotimes_{j=1}^m|A_j\rangle$, each $|A_j\rangle$ one of the six one-qubit stabilizer states, and $L_j=\{A_j:A\in S\}$. Suppose that for every $j$ the set $L_j$ has one element or is one of $\{|+\rangle,|{+i}\rangle\}$, $\{|-\rangle,|{-i}\rangle\}$, $\{|0\rangle,|1\rangle\}$, $\{|+\rangle,|-\rangle\}$, $\{|{+i}\rangle,|{-i}\rangle\}$. Let $U\subseteq\{1,\dots,m\}$ contain each $j$ independently with probability $p_j$, where $p_j=0$ if $|L_j|=1$, $p_j=1$ if $L_j\in\{\{|+\rangle,|-\rangle\},\{|{+i}\rangle,|{-i}\rangle\}\}$, and $p_j=1-2^{-1/2}$ otherwise. Then, with $W_S=\mathrm{span}\{|A\rangle:A\in S\}$,
$$\|P_{W_S}|T\rangle^{\otimes m}\|^2\ \le\ \frac{F^m}{\mathbb E_U\max\big(R^{-1},\prod_{j\in U}|L_j|^{-1}\big)}\ \le\ R\,F^m .$$

## Description

What it says. Subadditive capture (SA_T, [[S41673]]) holds for product stabilizer spans whose letters at each qubit come from one of five two-element sets: the two states of fidelity $F$ with $T$ (top pair), the two of fidelity $1-F$ (bottom pair), or an orthogonal pair. It contains [[S41670]] (top pair at every qubit) and lets the letter set change from qubit to qubit.

Proof (pointer, Theorem 2). Normalise $x_a=a/\langle T|a\rangle$; then capture is $\mathbf 1^*K^{-1}\mathbf 1$ for the kernel $K(A,B)=\prod_jk(A_j,B_j)$, $k(a,b)=\langle a|b\rangle/(\langle a|T\rangle\langle T|b\rangle)$, and SA_T is $K\succeq(\xi^m/R)J$ ($\xi=1/F$). For each allowed $L_j$ there is a one-qubit minorant $k|_{L_j}\succeq q_jJ+(\xi-q_j)I$ with $q_j=\xi(1-p_j)$. Tensoring gives $K\succeq\xi^m\,\mathbb E_U\,J_{U^c}\otimes I_U$, and Cauchy-Schwarz on the marginals of $\mu$ on $U$ (at most $\min(R,\prod_{j\in U}|L_j|)$ nonzero values, total $\sum\mu$) gives the bound.

Limits. Not covered: a qubit carrying three or more letters, or one of the ten other pairs (top with middle, middle with bottom, top with the non-orthogonal bottom state). For those no one-qubit minorant of this kind exists ([[S42044]], part 1), so a different argument is needed. An annealing search over general product spans ($7\le m\le16$, all six letters) found ratio $\mathrm{cap}/(RF^m)$ at most $0.768$, always at top-letter sets.

Does not move [[S41800]] or [[S41810]]: product spans are far from the entangled spans those goals need.

## Evidence

`attacks/auto-S41673-product-spans/01-product-spans.md`, Lemma 1, Lemma 2.1 and Theorem 2; search in §5 (`attacks/auto-S41673-product-spans/product_search.py`). One-qubit minorants checked numerically by `attacks/auto-S41673-product-spans/check_pairs.py`.

## History

- 2026-12-02 created by agent A (claim PR #29, ids S42043-S42079).
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S41673-product-spans/02-referee-S42043.md`). Remarks: the Clifford coordinates are not needed for this card (they serve S42044); $p_j=1$ would also be valid for $\{|0\rangle,|1\rangle\}$, but the stated $p_j=1-2^{-1/2}$ is stronger.
