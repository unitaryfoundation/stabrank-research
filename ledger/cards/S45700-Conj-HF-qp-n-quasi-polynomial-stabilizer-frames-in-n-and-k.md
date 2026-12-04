---
id: S45700
aliases: [S45700]
kind: conjecture
title: Conj HF_qp^n - every list of k unit stabilizer states on n qubits has a frame of at most 2^(C log2^b(2nk)) unit stabilizer states with smallest Gram eigenvalue at least 2^(-C log2^b(2nk)); equivalent to HF_qp (S44101)
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-n-uniformity
uses: [S0001]
assumes: []
concludes: []
related: [S44101, S45701, S45702, S43742, S43860, S45300, S45180]
proofs: []
referees: []
superseded_by:
lean:
tags: [extent, rank-extent, conditioning, superspace, gram, open]
statement_sha: 45a100199c871d49
---

## Statement

There are constants $C\ge1$ and $b\ge1$ such that for all $n,k\ge1$, every list of $k$ unit stabilizer states on $n$ qubits has a list $U$ of unit stabilizer states on $n$ qubits whose span contains theirs, with $|U|\le2^{C\log_2^b(2nk)}$ and smallest Gram eigenvalue $\lambda_{\min}(G(U))\ge2^{-C\log_2^b(2nk)}$.

## Description

This is HF_qp ([[S44101]]) with the bounds allowed to grow quasi-polynomially in $n$ as well as in $k$. It is equivalent to HF_qp:
- [[S45701]] proves that it implies HF_qp;
- [[S45702]] proves the converse.

It is needed only for $n\le k\,\mathrm{polylog}(k)$. Its polynomial case, $b=1$, gives HF ([[S43742]]).

Known $n$-dependent bounds:
- For block-product lists, [[S43860]] gives orthonormal frames of size $(n+1)^{(2^{b+1}+2)\ln k}$, which has this form. That class is closed under the logical encoding used in [[S45701]] (block-wise Cliffords), so the proof of [[S45701]] recovers the quasi-polynomial bound of [[S44100]] on it.
- For general lists the only known bound is $2^n$.
