---
id: S2525
aliases: [S2525]
kind: proposition
title: parity decision tree subadditivity and telescoping pure-Z and pure-X block elimination for approximate degree
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S1421, S1425, S2520, S2521]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: [attacks/round35-repair/referee-R04.md]
superseded_by:
tags: [approximate-degree, block-elimination, decision-tree, telescoping, sinha-lovitz, round31]
lean:
statement_sha: df0cc58030f42fe4
---

## Statement

For $f:\mathbb F_2^n\to\{0,1\}$ and $\epsilon\in(0,1)$, let $\deg_\epsilon(f)$ be the least degree of $p\in\mathbb F_2[x_1,\dots,x_n]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$ ($x$ uniform on $\mathbb F_2^n$). Then:
1. (Parity decision tree subadditivity): For any parity decision tree $T$ of depth $d$ partitioning $\mathbb F_2^n$ into leaf affine flats $L\in\mathrm{Leaves}(T)$ of codimension $d_L\le d$,
$$\deg_\epsilon(f)\le\max_{L\in\mathrm{Leaves}(T)}\bigl(d_L+\deg_\epsilon(f|_L)\bigr)\le d+\max_{L\in\mathrm{Leaves}(T)}\deg_\epsilon(f|_L).$$
2. (Telescoping pure-$Z$ flat block elimination): Suppose $r$ terms ($1\le r\le k$) in a $k$-term stabilizer decomposition of $f$ have supports $A_1,\dots,A_r$ contained in a common affine flat $A_{\mathcal C}$ of codimension $\ell_Z=\mathrm{codim}(A_{\mathcal C})\ge1$. For any $\delta\in(0,\epsilon)$ and $s:=\lceil\log_2(1/\delta)\rceil$:
   - If $\ell_Z\ge s$, there exist $s$ disjoint affine flats $B_1,\dots,B_s\subseteq\mathbb F_2^n\setminus A_{\mathcal C}$ with $\mathrm{codim}(B_j)=j$ and $\chi(f|_{B_j})\le k-r$ for all $1\le j\le s$ such that
   $$\deg_\epsilon(f)\le\lceil\log_2(1/\delta)\rceil+\max_{1\le j\le s}\deg_{\epsilon-\delta}\bigl(f|_{B_j}\bigr).$$
   - If $1\le\ell_Z<s$, there exist $\ell_Z$ disjoint affine flats $B_1,\dots,B_{\ell_Z}$ partitioning $\mathbb F_2^n\setminus A_{\mathcal C}$ with $\mathrm{codim}(B_j)=j$ and $\chi(f|_{B_j})\le k-r$ such that
   $$\deg_\epsilon(f)\le\ell_Z+\max\Bigl(\deg_\epsilon\bigl(f|_{A_{\mathcal C}}\bigr),\,\max_{1\le j\le\ell_Z}\deg_\epsilon\bigl(f|_{B_j}\bigr)\Bigr).$$
3. (Pure-$X$ translation block elimination): If $r$ terms in a $k$-term stabilizer decomposition of $f$ share a pure-$X$ signed Pauli stabilizer $g=(-1)^cX^a$ ($a\in\mathbb F_2^n\setminus\{0\}$, $c\in\{0,1\}$), then $Q_gf=\frac12(I-g)f$ satisfies $\chi(Q_gf)\le k-r$, and $2(Q_gf)(x)\equiv(\Delta_af)(x):=f(x)\oplus f(x\oplus a)\pmod2$ with $\deg_{2\epsilon}(\Delta_af)\le\max(0,\deg_\epsilon(f)-1)$.

## Description

Analyzes the effect of Sinha-Lovitz Pauli block elimination (arXiv:2610.06819, Lemma 3.4) directly on $\mathbb F_2$-approximate degree when the eliminating stabilizers lie in the pure-$Z$ subgroup $\mathcal Z_n$ or the pure-$X$ subgroup $\mathcal X_n$. (1) On a parity decision tree $T$, the leaf indicators $\mathbf 1_L(x)$ are pairwise disjoint with $\deg_{\mathbb F_2}(\mathbf 1_L)=d_L$ and measure $2^{-d_L}$ summing to $1$, so $p(x)=\sum_L\mathbf 1_L(x)p_L(x)\bmod2$ has error $\sum_L 2^{-d_L}\epsilon=\epsilon$ with no union-bound degradation and additive degree overhead $d_L$. (2) When $r$ terms share $m=\min(\ell_Z,s)$ defining equations $b_1\cdot x=c_1,\dots,b_m\cdot x=c_m$, the telescoping flats $B_j=\{b_1\cdot x=c_1,\dots,b_{j-1}\cdot x=c_{j-1},b_j\cdot x=c_j\oplus1\}$ ($1\le j\le m$, corresponding to $\Pi_j=Q_{g_j}\prod_{i<j}P_{g_i}$ for $g_i=(-1)^{c_i}Z^{b_i}$) eliminate all $r$ terms simultaneously on every $B_j$; if $\ell_Z\ge s$, the remaining flat $A'_s$ has measure $2^{-s}\le\delta$ and is approximated by $0$, so all $r$ terms are eliminated at an additive degree cost of only $+s$. (3) For a pure-$X$ Pauli $g=(-1)^cX^a$, $Q_g$ is a finite-difference operator that preserves real polynomial degree and reduces mod $2$ to the directional derivative $\Delta_a$.

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 5.1, Proposition 5.1.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Correct. Clause 1 is the leaf-measure sum; clause 2 follows with $2^{-s}\le\delta$; clause 3 uses Lemma 2.9 of the pointer and the derivative drop. Every inequality rechecked. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
