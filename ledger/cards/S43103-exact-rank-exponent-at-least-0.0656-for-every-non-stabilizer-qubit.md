---
id: S43103
aliases: [S43103]
kind: theorem
title: Exact rank exponent at least a - 1/2 + 1/(16a) = 0.0656 for products of non-stabilizer qubits, a = log2(4/3); in particular c_T > 0.0656 (Liu-Zhou Proposition A.1)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-rectangular-exponent
uses: [S0001, S0300, S43101, S43102]
related: [S41810, S41570, S41809, S41816, S41818, S0006, S43104]
proofs: [attacks/auto-S41810-rectangular-exponent/README.md#01-proof, "literature: Y. Liu, H. Zhou, Exponential lower bounds on exact stabilizer rank of magic states, arXiv:2612.02236v1 (2026-12-01), Proposition A.1"]
referees: [attacks/auto-S41810-rectangular-exponent/referees.md#03-referee-s43103, attacks/auto-S41810-rectangular-exponent/referees.md#06-referee-s43103-second]
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, unchecked-import]
lean:
statement_sha: 63c2fc7173d3e9e3
---

## Statement

Let $a=\log_2(4/3)$ and $c_*=a-\frac12+\frac1{16a}=0.065626\ldots$ Let $\psi_1,\dots,\psi_n$ be single-qubit vectors, none of them a multiple of a stabilizer state. Then
$$\chi(\psi_1\otimes\dots\otimes\psi_n)\ \ge\ 2^{c_*n}.$$
In particular $c_T\ge c_*>\frac1{16}$ in the notation of [[S0300]].

## Description

Proposition A.1 of Liu and Zhou (arXiv:2612.02236), for single-qubit factors. It is about five times the ledger's previous best $c_T>0.0134620017$ ([[S41816]]) and exceeds the benchmark $7/500$ of [[S41810]]. For an arbitrary non-stabilizer qubit it replaces $120/19121$ ([[S41818]]), and it holds for products of different states. The upper bound is $c_T\le\log_2(3)/4=0.3962$ ([[S0006]]).

Proof. Put $k=2a=\log_2(16/9)\in(\frac12,1]$ and let $\phi$ be the spectral point of [[S43101]] at this $k$. Then $a\,d_\phi(B,C)+\frac12(d_\phi(A,B)+d_\phi(A,C))-1=\frac12\big(k\,d_\phi(B,C)+d_\phi(A,B)+d_\phi(A,C)\big)-1\ge\frac12\big(1+2a+\frac1{8a}\big)-1=c_*$, and [[S43102]] gives the bound. The last clause is the case $\psi_j=|T\rangle$ with the infimum form of $c_T$.

**What it rests on.** Two imports. [[S43102]] rests on Li's inequality [[S43100]], which is refereed here and is itself a strong statement about matrix multiplication. The spectral point comes from [[S43101]], the lower bound $\omega_{\mathbb C}(1,k,1)\ge1+k+\frac1{4k}$, which belongs to the "$\omega=9/4$" preprints of November 2026 and has not been checked by anyone on this project. If that bound fails, this card falls with it; by [[S43104]] the route gives a positive exponent only if $\omega_{\mathbb C}>2$. It does not use the Euclidean prices [[S41562]] on which [[S41570]] and [[S41809]] rest.

The paper's Theorem 1, $\chi(T^{\otimes n})\ge2^{n/384}$ from the Euclidean prices, is weaker than [[S41809]] and is not carded.

## Evidence

`attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 6. Numerically $a=0.4150374993$, $\frac1{16a}=0.1505888025$, $c_*=0.0656263018$.

## History

- 2026-12-02 created from Liu–Zhou, arXiv:2612.02236v1, Appendix A, at the owner's request. Not yet refereed.
- 2026-12-02 two referees, fresh-context subagents working independently (`attacks/auto-S41810-rectangular-exponent/referees.md#03-referee-s43103` and `attacks/auto-S41810-rectangular-exponent/referees.md#06-referee-s43103-second`): both Correct, in the sense that the Statement follows from the Statements of the cards in `uses`; both say explicitly that they did not check [[S43101]]. $k=2a\in(\frac12,1]$ and $c_*=0.0656263018$ recomputed by hand. Status set to refereed; the effective status stays at proved, because [[S43101]] has no referee and its proof is unchecked. Tag `unchecked-import` added and the paragraph on dependence reworded after their remarks.
