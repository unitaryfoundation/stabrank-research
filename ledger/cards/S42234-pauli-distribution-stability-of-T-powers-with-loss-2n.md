---
id: S42234
aliases: [S42234]
kind: theorem
title: Pauli-distribution stability of T powers with loss 2n - if the Pauli distribution of f is within total variation t of that of T^n, some Pauli image Q T^n has fidelity at least 1 - 2nt with f, so chi(f) >= chi_delta(T^n) whenever 2nt <= delta^2
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-pauli-distribution-stability
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41800, S41166, S42221, S41578]
proofs: [attacks/auto-S41800-pauli-distribution-stability/README.md#01-per-qubit-stability]
referees: [attacks/auto-S41800-pauli-distribution-stability/referees.md#01-referee-s42234]
superseded_by:
tags: [pauli-spectrum, approximate-rank, T-state, fidelity]
lean:
statement_sha: 9bf942562e961f0a
---

## Statement

For a unit vector $f$ on $n$ qubits let $\Xi_f(P)=\langle f|P|f\rangle^2/2^n$ for the $4^n$ Hermitian Pauli strings $P$ (tensor products of $I,X,Y,Z$); it is a probability distribution. Let $t=\frac12\sum_P|\Xi_f(P)-\Xi_{T^{\otimes n}}(P)|$, and for each qubit $j$ let $t_j\le t$ be the total variation distance between the marginals of $\Xi_f$ and $\Xi_{T^{\otimes n}}$ on the letter at position $j$. Then:

1. There is a Pauli string $Q$ with $|\langle f|QT^{\otimes n}\rangle|^2\ge1-2\sum_jt_j\ge1-2nt$.
2. If $0<\delta<1$ and $2nt\le\delta^2$, then $\chi(f)\ge\chi_\delta(T^{\otimes n})$, with $\chi$ as in [[S0001]] and $\chi_\delta$ as in [[S0040]].

## Description

A state whose Pauli distribution is close to that of $T^{\otimes n}$ is close to a Pauli image of $T^{\otimes n}$. The proof works one qubit at a time. The one-qubit marginal of $\Xi_f$ is an explicit function of the Bloch vector of the reduced state, $\frac14(1+|r|^2,\,1+r_x^2-r_y^2-r_z^2,\,1-r_x^2+r_y^2-r_z^2,\,1-r_x^2-r_y^2+r_z^2)$. A union bound over the $n$ qubits then gives clause 1.

The factor $n$ comes only from the union bound. Numerically, the ratio $(1-\max_QF)/t$ stays below $1.5$ for $n\le4$. The uniform form is Conjecture STAB (S42236), and S42237 reduces it to a classical linearity test (S42235).

Use. Clause 2 says that a fixed-error lower bound on $\chi_\delta(T^{\otimes n})$ bounds the rank of every state whose Pauli distribution is within $\delta^2/(2n)$ of that of $T^{\otimes n}$. An argument that sees a state only through its Pauli distribution therefore loses nothing at polynomially small total variation.

Pending in PR 102, which is not merged: the Pauli-distribution rank $\chi^\Xi_t$ (S42231) and question PDR (S42232). Clause 2 shows that [[S41800]] implies PDR with $C=2$, and S42233 gives the converse, so PDR is equivalent to the goal. That reduction card waits for PR 102.

## History

- 2026-12-02 created by agent E (run 22, PR 105).
- 2026-12-02 refereed: Correct (fresh-context referee). The referee notes that the per-qubit constant 2 is sharp (a qubit maximally entangled with the rest has $t_j=\frac14$ and loss $\frac12$), and that the per-qubit loss is in fact at most $\frac12(1-\sqrt{1-4t_j})$.
