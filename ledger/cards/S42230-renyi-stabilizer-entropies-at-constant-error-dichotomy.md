---
id: S42230
aliases: [S42230]
kind: theorem
title: Renyi stabilizer entropies at constant error - for alpha > 1 the delta-ball around T^k contains a vector with M_alpha = O(log 1/delta), for alpha <= 1 rank-2 states reach M_alpha >= n/2 - 4, and the Shannon case forces a pair at Lagrangian distance (1/2 - 2 sqrt 2 delta) k - 2 log2 M - 1 in every capturing span
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42230-renyi-constant-error
uses: [S0001, S0040, S41400]
assumes: []
concludes: []
related: [S41166, S42221, S42222, S42223, S41583, S42080, S41800]
proofs: [attacks/auto-S42230-renyi-constant-error/README.md#01-renyi-dichotomy]
referees: [attacks/auto-S42230-renyi-constant-error/referees.md#01-referee-s42230]
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, barrier, T-state, approximate-rank]
lean:
statement_sha: fba5c39ae6d61830
---

## Statement

For a unit vector $f$ on $n$ qubits let $\Xi_P(f)=\langle f|P|f\rangle^2/2^n$ over the $4^n$ Hermitian Paulis $P_{a,b}=i^{a\cdot b}X^aZ^b$ (a probability distribution). Let $M_1(f)=H(\Xi(f))-n$ with $H$ the Shannon entropy in bits, and $M_\alpha(f)=\frac1{1-\alpha}\log_2\sum_P\Xi_P(f)^\alpha-n$ for $\alpha\in(0,\infty)\setminus\{1\}$; for $\alpha>1$ this is $-\log_2\Psi_\alpha(f)/(\alpha-1)$ with $\Psi_\alpha$ as in [[S41400]]. Then $M_1(T^{\otimes k})=k/2$, and:

1. For every $\alpha>1$, $k\ge1$ and $\delta\in(0,1]$ there is a unit vector $v$ on $k$ qubits with $|\langle v|T^{\otimes k}\rangle|^2=1-\delta^2$ and $M_\alpha(v)\le\frac{\alpha}{\alpha-1}\log_2(4\delta^{-4})$.
2. For every $n\ge1$, the state $f_n=(|0^n\rangle+|+^n\rangle)/\||0^n\rangle+|+^n\rangle\|$ has $\chi(f_n)\le2$ and $M_\alpha(f_n)\ge\frac n2-4$ for every $\alpha\in(0,1]$.
3. For unit vectors $v,w$ on $n$ qubits, $|M_1(v)-M_1(w)|\le2nt+1$ with $t=\min\big(1,\sqrt2\sqrt{1-|\langle v|w\rangle|^2}\big)$. In particular $M_1(v)\ge(\frac12-2\sqrt2\,\delta)k-1$ whenever $v$ is a unit vector on $k$ qubits with $|\langle v|T^{\otimes k}\rangle|^2\ge1-\delta^2$.
4. Let $\phi_1,\dots,\phi_M$ be stabilizer states on $k$ qubits whose span $V$ satisfies $\|P_VT^{\otimes k}\|^2\ge1-\delta^2$. With $d(\phi,\phi')=k-\dim(G_\phi\cap G_{\phi'})$, where $G_\phi\subseteq\mathbb F_2^{2k}$ is the stabilizer group modulo phases, we have $\max_{i<j}d(\phi_i,\phi_j)\ge(\frac12-2\sqrt2\,\delta)k-2\log_2M-1$, the maximum read as $0$ when $M=1$.

## Description

A barrier for the stabilizer-Renyi line at fixed error, with a positive companion.

- Clause 1: for $\alpha>1$, $M_\alpha$ is not robust. Its infimum over the $\delta$-ball around $T^{\otimes k}$ is $O_\alpha(\log\frac1\delta)$, while $M_\alpha(T^{\otimes k})$ is linear in $k$. A bound $M_\alpha(f)\le g(\chi(f))$, such as [[S41166]] at $\alpha=2$, therefore bounds $\chi_\delta(T^{\otimes k})$ only when $\log_2\frac1\delta=\Omega_\alpha(k)$.
- Clause 2: for $\alpha\le1$, $M_\alpha$ is not bounded by any function of the rank. At $\alpha=1$ it is robust (clause 3). For $\alpha<1$ it is not robust either: the referee's example $|0^n\rangle+s|+^n\rangle$ with constant $s$ has $M_\alpha\ge n-O(1)$ at constant fidelity with $|0^n\rangle$.
- So the route from stabilizer-Renyi bounds to [[S41800]] must pass through exponentially small error, as [[S42223]] (to [[S41583]]) does, and as the WTE reduction S42227 (PR 88) does.

Clause 4 is a necessary condition on approximants at constant error, $\delta<1/(4\sqrt2)$. It improves clause 4 of S42229 (PR 91), which needs error $2^{-\lambda k}$ and gives $\lambda k$ with $\lambda=\log_2\frac43$. The support count in its proof is clause 1 of S42229; the proof file repeats it so that this card does not depend on an unmerged card.

## History

- 2026-12-02 created by agent E (run 20, PR 99).
- 2026-12-02 refereed by a fresh referee: Correct with minor fixes (`attacks/auto-S42230-renyi-constant-error/referees.md#01-referee-s42230`).
  - The referee re-derived all four clauses and the preamble; the Statement is unchanged.
  - Fixes folded in:
    - the proof now applies Fannes-Audenaert at the true distance before bounding it (F1);
    - the proof now covers the trivial range $\delta\ge1/(4\sqrt2)$ before normalising (F2);
    - the Description now says that $\alpha<1$ is not robust either (F3).
