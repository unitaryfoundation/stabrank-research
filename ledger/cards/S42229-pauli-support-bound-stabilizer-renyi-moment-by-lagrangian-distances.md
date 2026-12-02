---
id: S42229
aliases: [S42229]
kind: theorem
title: Pauli-support bound - Psi_q of a sum of s stabilizer states is at least (sum over pairs of 2^(d_ij))^(-(q-1)), d_ij the Lagrangian distance of the stabilizer groups; spans capturing T^k contain a pair at distance above log2(4/3) k - 2 log2 M - log2 13
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42229-pauli-support
uses: [S0001, S0040, S41400, S42222]
assumes: []
concludes: []
related: [S42221, S41166, S41401, S41480, S42223, S40641]
proofs: [attacks/auto-S42229-pauli-support/README.md#01-pauli-support]
referees: [attacks/auto-S42229-pauli-support/referees.md#01-referee]
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, lower-bound, T-state, approximate-rank]
lean:
statement_sha: c925e0c5bcc78a68
---

## Statement

For a stabilizer state $\phi$ on $n$ qubits let $G_\phi\cong\mathbb F_2^n$ be its stabilizer group modulo phases, a Lagrangian subspace of $\mathbb F_2^{2n}$. For stabilizer states $\phi,\phi'$ put $d(\phi,\phi')=n-\dim(G_\phi\cap G_{\phi'})$. For a unit vector $f$ let $N(f)$ be the number of Paulis $P$ modulo phases with $\langle f|P|f\rangle\ne0$, and $\Psi_q$ as in [[S41400]].

1. For stabilizer states $\phi,\phi'$, the set $\{P:\langle\phi|P|\phi'\rangle\ne0\}$ is empty or has exactly $2^{n+d(\phi,\phi')}$ elements. Hence if $f=\sum_{j=1}^sc_j\phi_j$ with stabilizer states $\phi_j$ and $d_{ij}=d(\phi_i,\phi_j)$, then $N(f)\le\sum_{1\le i\le j\le s}2^{n+d_{ij}}$.
2. For every unit vector $f$ and real $q\ge1$, $\Psi_q(f)\ge(2^n/N(f))^{q-1}$. So for $f$ as in (1), unit, $\Psi_q(f)\ge\big(\sum_{i\le j}2^{d_{ij}}\big)^{-(q-1)}$.
3. With $D=\max_{i<j}d_{ij}$ (and $D=0$ if $s=1$): $\Psi_2(f)\ge\big(s+\binom s22^D\big)^{-1}\ge s^{-2}2^{-D}$.
4. Let $\lambda=\log_2\frac43$, $k\ge1$, and let $\phi_1,\dots,\phi_M$ be stabilizer states on $k$ qubits whose span $V$ satisfies $\|P_VT^{\otimes k}\|^2\ge1-2^{-2\lambda k}$ (so $M\ge\chi_{2^{-\lambda k}}(T^{\otimes k})$ as in [[S0040]]). Then $\max_{i<j}d(\phi_i,\phi_j)>\lambda k-2\log_2M-\log_213$, the maximum read as $0$ when $M=1$. If instead $T^{\otimes k}=\sum_{j\le M}c_j\phi_j$ exactly, then $\max_{i<j}d(\phi_i,\phi_j)\ge\lambda k-2\log_2M$.

## Description

The bounds are in the number of terms $s$, so they bear on the questions below through decompositions with $s=\chi(f)$ terms.
- Clause (3) gives the polynomial bound of [[S42221]] with degree $2+D/\log_2s$ for $f$ with a $\chi(f)$-term decomposition of diameter $D=O(\log s)$.
- It gives the quasi-polynomial bound of S42226 (PR 88) with any constant $c'>c$ when such a decomposition has diameter at most $c\log_2^2s$; this is useful for S42226 only when $c<\frac1{8\log_215}$ strictly, since the factor $s^{-2}$ costs an arbitrarily small increase of the constant.
- So a counterexample to either question needs every optimal decomposition to have large diameter.

Large diameter alone is not the hard case. When the minimum pairwise distance is at least $2\log_2s+O(1)$, the terms are nearly orthogonal ($|\langle\phi_i|\phi_j\rangle|\le2^{-d_{ij}/2}$). Then $F_S\ge1/(6s)$, and the fidelity bound gives $\Psi_2\ge F_S^4\ge(6s)^{-4}$ (attempt line of run 15 on [[S42219]]). What is left is decompositions that are locally close and globally far, such as chains. These are also the configurations where the Gram matrix degenerates ([[S40641]]).

Clause (4) is a necessary condition on approximants of $T^{\otimes k}$: a span of polynomially many stabilizer states that captures $T^{\otimes k}$ to error $2^{-\lambda k}$ must contain two states at Lagrangian distance at least $0.415k-O(\log k)$.

## History

- 2026-12-02 created by agent E (run 19, PR 91).
- 2026-12-02 refereed: fresh referee, Correct with minor fixes (`attacks/auto-S42229-pauli-support/referees.md#01-referee`). All four clauses were re-derived from first principles. The fixes were folded in before the statement was first sealed: the convention $D=0$ for $M=1$ in clause 4, "$\le$" in the proof of clause 4, the remark that the bounds concern $\chi(f)$-term decompositions and need $c$ strictly below the S42226 threshold, and the distance threshold $2\log_2s+O(1)$ for near-orthogonality.
