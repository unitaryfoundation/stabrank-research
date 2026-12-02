---
id: S42231
aliases: [S42231]
kind: theorem
title: Pauli-distribution rank - chi^Xi_t(psi), the least rank of a state whose Pauli distribution is within total variation t of that of psi, satisfies chi^Xi_(sqrt2 delta) <= chi_delta; it is exact at t = 0 for T powers (Xi_f = Xi_(T^n) only for Pauli images of T^n); and TV <= t forces every one-qubit marginal to have purity >= 1 - 2t
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42231-pauli-distribution-rank
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41800, S41400, S42221, S41166, S41578]
proofs: [attacks/auto-S42231-pauli-distribution-rank/README.md#01-relaxation]
referees: [attacks/auto-S42231-pauli-distribution-rank/referees.md#01-referee-s42231]
superseded_by:
tags: [pauli-spectrum, approximate-rank, T-state, stabilizer-renyi]
lean:
statement_sha: 3641eb043a8ec44a
---

## Statement

For a unit vector $f$ on $n$ qubits let $\Xi_f(P)=\langle f|P|f\rangle^2/2^n$ for the $4^n$ Hermitian Paulis $P_{a,b}=i^{a\cdot b}X^aZ^b$; it is a probability distribution. Let $\mathrm{TV}(p,q)=\frac12\|p-q\|_1$. For a unit vector $\psi$ and $t\ge0$ put
$$\chi^\Xi_t(\psi)=\min\{\chi(f):f\text{ a unit vector on the same qubits},\ \mathrm{TV}(\Xi_f,\Xi_\psi)\le t\}.$$

1. For unit vectors $v,w$, $\mathrm{TV}(\Xi_v,\Xi_w)\le\sqrt2\sqrt{1-|\langle v|w\rangle|^2}$. Consequently $\chi^\Xi_{\sqrt2\delta}(\psi)\le\chi_\delta(\psi)$ for every unit $\psi$ and $\delta\ge0$, with $\chi_\delta$ as in [[S0040]].
2. Let $f$ be a unit vector with $\mathrm{TV}(\Xi_f,\Xi_{T^{\otimes n}})\le t$. Then for every qubit $j$, the reduced state $\rho_j$ of $f$ on $j$ has $\mathrm{tr}\rho_j^2\ge1-2t$, and the Paulis with $Z$ at position $j$ carry $\Xi_f$-mass at most $t$.
3. $\Xi_f=\Xi_{T^{\otimes n}}$ if and only if $f$ equals $(P_1\otimes\cdots\otimes P_n)T^{\otimes n}$ up to a phase for some $P_j\in\{I,X,Y,Z\}$. In particular $\chi^\Xi_0(T^{\otimes n})=\chi(T^{\otimes n})$.

## Description

The relaxation $\chi^\Xi$ keeps only the information in the Pauli distribution, which is what Bell-difference sampling and the stabilizer Rényi entropies see. Clause 1 gives $\chi^\Xi_{\sqrt2\delta}\le\chi_\delta$, so a lower bound on $\chi^\Xi$ is a lower bound on $\chi_\delta$. Heuristically, an argument that sees a state only through a TV-continuous function of $\Xi$ cannot tell an approximation counted by $\chi_\delta$ from one counted by $\chi^\Xi$, so it bounds $\chi^\Xi$; this is a remark, not a theorem. The question card S42232 asks whether $\chi^\Xi$ of $T$ powers is superquadratic. The reduction S42233 shows that a yes gives [[S41800]].

Clause 3 says the relaxation loses nothing at $t=0$. Whether it loses anything at small $t$ is a stability question, discussed in S42232. Clause 2 is the per-qubit form of stability.

## History

- 2026-12-02 created by agent E (run 21, PR 102).
- 2026-12-02 refereed: Correct with minor fixes (fresh-context referee). F1 citation for Pauli invariance of $\chi$ fixed in the proof; F3 sharper TV bound noted; Description sentence on TV-continuous arguments marked as heuristic.
