---
id: S44380
aliases: [S44380]
kind: theorem
title: Two-letter product lists are their own polynomial stabilizer frames - k block-product stabilizer states that use at most two letters on each block have Gram least eigenvalue at least k^(-2), so their span has tau_stab at most k^3 and extent at most k^3 ||v||^2, for every n and every block size
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-two-letter-lists
uses: [S0001, S2301, S40887]
assumes: []
concludes: []
related: [S43742, S43822, S43860, S43900, S42120, S39565]
proofs: [attacks/auto-S43742-two-letter-lists/README.md#01-two-letter-lists]
referees: [attacks/auto-S43742-two-letter-lists/referees.md#02-referee-s44380]
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, gram, block-product, NORM-BASED]
lean:
statement_sha: c8056a41a503d40e
---

## Statement

Let $B_1,\dots,B_N$ partition $[n]$ into nonempty blocks of any sizes, and for each $j$ let $e_{j,0},e_{j,1}$ be unit vectors on $B_j$ with $|\langle e_{j,0}|e_{j,1}\rangle|\le\frac34$. For $x\in\{0,1\}^N$ let $\psi_x=\bigotimes_je_{j,x_j}$. Then for every nonempty $S\subseteq\{0,1\}^N$, the Gram matrix $(\langle\psi_x|\psi_y\rangle)_{x,y\in S}$ has least eigenvalue at least $|S|^{-2}$.

Consequently, let $s_1,\dots,s_k$ be pairwise non-proportional unit stabilizer states on $n$ qubits such that, for each block $B_j$, at most two stabilizer rays occur as the factor of the $s_i$ on $B_j$ (every $s_i$ being, up to a phase, a tensor product over the blocks of unit representatives of these rays). Let $C$ be an $n$-qubit Clifford unitary and $V=\mathrm{span}\{Cs_1,\dots,Cs_k\}$. Then the Gram matrix of $(Cs_i)$ has least eigenvalue at least $k^{-2}$; every $v=\sum_ic_iCs_i$ has $\|c\|_2^2\le k^2\|v\|^2$ and $\xi(v)\le k^3\|v\|^2$; and $\tau_{\rm stab}(V)\le k^3$ ([[S40887]]).

## Description

Proof (`README.md#01-two-letter-lists`): induction on the number of blocks.
- On the first block the letter Gram matrix is $\begin{pmatrix}1&z\\\bar z&1\end{pmatrix}=(1-|z|)I+|z|\,\omega\omega^*$, with $\omega$ a vector of unimodular entries.
- So the Gram form of $S$ is $(1-|z|)$ times the forms of the two halves $S_0,S_1$, plus $|z|$ times the form of their merged projection $S_0\cup S_1$.
- The induction hypothesis makes this lower bound diagonal over the points of $S_0\cup S_1$. On a point of $S_0\cap S_1$ it is a $2\times2$ matrix.
- That matrix dominates $k^{-2}I$ because $((1-s)^{-2}-1)(s^{-2}-1)=1+2/(s(1-s))\ge9\ge(|z|/(1-|z|))^2$, where $s=|S_1|/|S|$.
- For stabilizer letters, distinct rays overlap by at most $2^{-1/2}$. NORM-BASED.

**What it says.** For this class of lists, HF ([[S43742]]) holds with $A=1$ and $C=2$: the list is its own frame, with no dependence on $n$ or on the block sizes. The basis lies inside the span, which is the form of IN-SPAN ([[S43822]]). The frames of [[S43860]] for general block-product lists grow with $n$. Those of PR 130 (S44100, pending, named only) do not, but they are quasi-polynomial in $k$.

**Sharpness.** The first part is exact: the subcube $\{0,1\}^m$ with $|z_j|=\frac34$ has $\lambda_{\min}=4^{-m}=k^{-2}$. For stabilizer letters the exponent $2$ cannot go below $\log_2(2+\sqrt2)\approx1.77$: a subcube $S=\{0,1\}^m$ with letters $|0\rangle,|{+}\rangle$ has $\lambda_{\min}=(1-2^{-1/2})^m=k^{-\log_2(2+\sqrt2)}$. A numerical probe never went past this value.

**Limits.** Three letters on a block are not covered. For instance $|0\rangle,|{+}\rangle,|{+}i\rangle$ on one qubit are linearly dependent, so the list need not be its own basis.

## Evidence

`attacks/auto-S43742-two-letter-lists/README.md#01-two-letter-lists`.

## History

- 2026-12-03 created by agent E (claim S43742, pull request 137), status proved.
- 2026-12-03 refereed: Correct, no required fixes (fresh-context referee, `02-referee-S44380`). Optional fixes 1-5 applied to the proof, and the Description now notes that the first part is exact. Status refereed.
