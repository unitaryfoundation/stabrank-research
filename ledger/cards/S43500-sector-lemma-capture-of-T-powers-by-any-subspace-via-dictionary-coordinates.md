---
id: S43500
aliases: [S43500]
kind: theorem
title: sector lemma - the capture of T^n by any subspace W is at most F^n / E_U[g_U(W)^(-1)], with g_U a Euclidean capture of the all-ones vector by the marginals of the plus/plus-i dictionary coordinates of W, and equality when dim W = 1
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42900-pauli-split
uses: [S0001, S0040, S41670]
assumes: []
concludes: []
related: [S42900, S41673, S41819, S4550, S41671]
proofs: [attacks/auto-S42900-pauli-split/README.md#02-sector-lemma]
referees: [attacks/auto-S42900-pauli-split/referees.md#01-referee-s43500]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification, product-states, NORM-BASED]
lean:
statement_sha: 17cbd0e3272ad578
---

## Statement

Let $\rho=2^{-1/2}$, $F=\cos^2(\pi/8)$, $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $u'_0=|+\rangle$, $u'_1=e^{-i\pi/4}|{+i}\rangle$, and $u'_A=\bigotimes_{j=1}^nu'_{A_j}$ for $A\in\{0,1\}^n$. The $u'_A$ form a basis of $(\mathbb C^2)^{\otimes n}$; write $w=\sum_A\mu_w(A)\,u'_A$. For $U\subseteq[n]$ let $(\pi_U\mu)(B)=\sum_{A:A_U=B}\mu(A)$ for $B\in\{0,1\}^U$, let $\mathbf 1_U$ be the all-ones vector on $\{0,1\}^U$, and let $\|\cdot\|_2$ and $\langle\cdot,\cdot\rangle_2$ be the Euclidean norm and inner product of coordinate vectors. For a subspace $W$ let $g_U(W)=\|P_U\mathbf 1_U\|_2^2$, with $P_U$ the Euclidean orthogonal projection onto $\{\pi_U\mu_w:w\in W\}$. Let $U$ be random, containing each $j\in[n]$ independently with probability $1-\rho$. Then:

1. $\|w\|^2=\mathbb E_U\|\pi_U\mu_w\|_2^2$ and $|\langle T^{\otimes n},w\rangle|^2=F^n\,|\sum_A\mu_w(A)|^2$ for every $w$;
2. for every subspace $W$, $\mathrm{cap}_W(T^{\otimes n})=\max_{w\in W,\|w\|=1}|\langle T^{\otimes n},w\rangle|^2$ satisfies
$$\mathrm{cap}_W(T^{\otimes n})\ \le\ \frac{F^n}{\mathbb E_U[g_U(W)^{-1}]}\ \le\ F^n\,\mathbb E_U[g_U(W)],$$
where $g_U(W)^{-1}=+\infty$ if $g_U(W)=0$ (and then the bound is $0$);
3. the first inequality of (2) is an equality when $\dim W=1$;
4. if $W$ is spanned by $R$ of the vectors $u'_A$, then $g_U(W)\le\min(R,2^{|U|})$.

## Description

Proof (`README.md#02-sector-lemma`). One-qubit Gram matrix $\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}=\rho J+(1-\rho)I$ and $\langle T,u'_0\rangle=\langle T,u'_1\rangle=\beta$ with $|\beta|^2=F$ give (1), as in [[S41670]]. For $w\in W$ and every $U$, $\sum_A\mu_w(A)=\langle\mathbf 1_U,\pi_U\mu_w\rangle_2$ and $\pi_U\mu_w$ lies in the range of $P_U$, so Cauchy-Schwarz gives $|\sum_A\mu_w(A)|^2\le g_U(W)\|\pi_U\mu_w\|_2^2$; average over $U$ and use (1). The second inequality is harmonic mean at most arithmetic mean. For $\dim W=1$ each Cauchy-Schwarz step is an equality. For (4), the range of $P_U$ is spanned by at most $\min(R,2^{|U|})$ distinct standard basis vectors. NORM-BASED.

What it says. It extends the sector proof of [[S41670]] from the $\{|+\rangle,|{+i}\rangle\}$ dictionary to every subspace. The capture of $T^{\otimes n}$ becomes, sector by sector, a Euclidean capture of the all-ones vector (the coordinate vector of $T$ up to a scalar) by the marginals of the coordinates. The marginal $\pi_U\mu_w$ is the coordinate vector of $\beta^{-|U^c|}(\langle T|^{\otimes U^c}\otimes I_U)w$: the qubits outside $U$ are contracted against $T$. Because (3) is an equality, no loss occurs for a single stabilizer state, and $\mathbb E_U[g_U(s)^{-1}]\ge1$ is equivalent to $|\langle s,T^{\otimes n}\rangle|^2\le F^n$ ([[S4550]]). Consequently [[S42900]] follows from $\mathbb E_U[g_U(W)^{-1}]\ge2^{-Cd^\gamma}$ for $d$-dimensional stabilizer spans, and [[S41673]] from $\mathbb E_U[g_U(W)^{-1}]\ge1/d$. These two sufficient conditions are not proved. For product stabilizer states $g_U(s)=\prod_{j\in U}r_j\le1$ with $r_j\in\{1,\xi/4,(\xi-1)/3\}$, $\xi=1/F$. An entangled state can have $g_U>1$: $(|00\rangle+i|11\rangle)/\sqrt2$ has $g_{\{1\}}=2$. So no termwise bound $g_U(W)\le\sum_ig_U(s_i)$ with $g_U(s_i)\le1$ holds in general. Exact tests at $n=3,4$ (`attacks/auto-S42900-pauli-split/sector_test.py`, `README.md#03-sector-numerics`) find the bound within a factor $1.3$ of the true capture on the spans of largest capture found by a heuristic search. It does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S42900-pauli-split/README.md#02-sector-lemma` (Lemma 4) and `#03-sector-numerics`.

## History

- 2026-12-02 created by agent C (PR 114), status proved.
- 2026-12-02 refereed Correct by a fresh referee (`01-referee-S43500`), no required fixes; all four items, the coordinate table and the entangled example recomputed by hand (the script was not re-run). Optional wording fix applied: the numerics are from a heuristic search.
