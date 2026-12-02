---
id: S42821
aliases: [S42821]
kind: theorem
title: the psi-chain of S40641 is one close-graph cluster with no Pauli fixing more than 4n+1 of its states, yet its span has extent at most (4/3)(L+1) - heavy-Pauli splitting barrier
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42125-square-rank-splitting
uses: [S0001, S40641, S42820]
assumes: []
concludes: []
related: [S42125, S39565, S2300, S4581, S4580]
proofs: [attacks/auto-S42125-square-rank-splitting/03-connected-chain-barrier.md]
referees: []
superseded_by:
tags: [barrier, heavy-pauli, chain, conditioning, extent, full-support, NORM-BASED]
lean:
statement_sha: de08b045a14a3a75
---

## Statement

Let $L\ge2$ and $n\ge9\log_2(2L)+14$ be integers, and use the notation of [[S40641]]: $\psi_0=1$, $\psi_k(x)=\prod_{j\le k}i^{\ell_j(x)}$, $B_k=\psi_{k-1}(-i)^{\ell_k}$, $\Phi=(1,B_1,\dots,B_L)$. For the linear forms $\ell_1,\dots,\ell_L\in\mathbb F_2^n$ given by [[S42820]], the list $\Psi=(\psi_0,\dots,\psi_L)$ of $L+1$ full-support stabilizer states on $n$ qubits satisfies:

1. $\Psi$ is linearly independent and $\mathrm{span}\,\Psi=\mathrm{span}\,\Phi$;
2. $|\langle\psi_{k-1},\psi_k\rangle|=2^{-1/2}\|\psi_{k-1}\|\,\|\psi_k\|$ for $1\le k\le L$;
3. for every non-identity Hermitian signed Pauli $g$ on $n$ qubits, at most $4n+1$ of the $\psi_k$ satisfy $g\psi_k=\pm\psi_k$;
4. every $v\in\mathrm{span}\,\Psi$ satisfies $\xi(v)\le\frac43(L+1)\|v\|^2$.

## Description

Proof (`03-connected-chain-barrier.md`). The identity $i^\ell=(1+i)-i(-i)^\ell$ gives $\psi_k=(1+i)\psi_{k-1}-iB_k$, a triangular change of basis between $\Psi$ and $\Phi$, so (1) follows from (1) of [[S40641]] and (4) from [[S42820]]. Independence forces $\ell_k\ne0$, so the consecutive overlap is $|\mathbb E\,i^{\ell_k}|=2^{-1/2}$. For (3), $\psi_k(x+a)\overline{\psi_k(x)}$ and $B_k(x+a)\overline{B_k(x)}$ are both a constant times $(-1)^{v_k(a)\cdot x}$ with $v_k(a)=\sum_{j\le k}(\ell_j\cdot a)\ell_j$, so $\psi_k$ and $B_k$ are fixed by exactly the same Paulis, and (3) of [[S40641]] applies. NORM-BASED.

What it says. With $L+1=\lfloor n^{2-\epsilon}\rfloor$ the list is in the rank regime of [[S42125]] (MESO), its close graph at every threshold below $2^{-1/2}$ is connected (a path, also on every consecutive sublist), and no Pauli fixes more than $4n+1$ of its states. So the step "a large close-graph cluster on $m$ qubits has a Pauli fixing $m^{1+\delta}$ of its states", which single-Pauli splitting with [[S2300]] clusters needs in order to reach MESO (`attacks/auto-S42125-square-rank-splitting/README.md`, notes 01 and 02), is false, on a list whose span has only linear extent. Such a cluster can be certified only by a re-basis of its span, as [[S42820]] does, not by a Pauli or a stabilizer code: any code containing more than $4n+1$ of the $\psi_k$ is the whole space. Unlike $\Phi$ itself, whose consecutive entries are orthogonal, $\Psi$ is a single cluster, so it bars the cluster form of the heavy-Pauli step and not only the list form ([[S40641]]). It does not refute [[S42125]], [[S39565]] or [[S4581]] and does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S42125-square-rank-splitting/03-connected-chain-barrier.md` (Theorem and its proof).

## History

- 2026-12-02 created by agent C (PR 95), status proved.
