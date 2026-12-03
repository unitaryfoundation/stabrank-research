---
id: S44820
aliases: [S44820]
kind: theorem
title: Block-product stabilizer lists with at most L independent letters per block are their own polynomial frames for any block sizes - Gram floor k^(-C_L) with C_L depending only on L, and the self-frame exponent must be at least log_L(2^L - 1)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-unbounded-blocks
uses: [S0001, S2301, S40887, S44460, S44580, S44621]
assumes: []
concludes: []
related: [S43742, S43822, S44100, S44180]
proofs: [attacks/auto-S43742-unbounded-blocks/README.md#01-unbounded-blocks]
referees: [attacks/auto-S43742-unbounded-blocks/referees.md#02-referee-s44820]
superseded_by:
lean:
tags: [conditioning, gram, superspace, extent, block-product, NORM-BASED]
statement_sha: e08b637dc36f9266
---

## Statement

Let $c(1)=1$ and $c(q)=\frac12q^{-5q/2}2^{-6q\log_2(2q)(2q)^{q(q-1)}}$ for $q\ge2$, the floor of [[S44621]], and for $L\ge2$ put $C_L=1+\log_2L+2\log_2(1/c(L))$.

1. Let $\{B_1,\dots,B_N\}$ be a partition of $[n]$ into nonempty blocks of any sizes, and let $s_1,\dots,s_k$ be pairwise non-proportional unit stabilizer states, each equal up to a phase to a tensor product over $j$ of unit stabilizer states on $B_j$. Suppose that on each block the distinct rays occurring as factors of the $s_i$ are linearly independent and at most $L$ in number, for an integer $L\ge2$. Let $F$ be an $n$-qubit Clifford unitary and $V=\mathrm{span}\{Fs_1,\dots,Fs_k\}$. Then the Gram matrix of $(Fs_i)$ has least eigenvalue at least $k^{-C_L}$, every $v\in V$ has $\xi(v)\le k^{1+C_L}\|v\|^2$, and $\tau_{\rm stab}(V)\le k^{1+C_L}$ ([[S40887]]).
2. For every $L\ge2$ and $m\ge1$ there is a list as in part 1 with $L$ letters on each of $m$ blocks of $L$ qubits and $k=L^m$ states whose Gram matrix has least eigenvalue at most $k^{-\log_L(2^L-1)}$. Hence a bound $\lambda_{\min}\ge A^{-1}k^{-C}$ for all lists of part 1 with a given $L$ requires $C\ge\log_L(2^L-1)\ge(L-1)/\log_2L$.

## Description

**Proof** (`attacks/auto-S43742-unbounded-blocks/README.md#01-unbounded-blocks`).
- Part 1: the Gram matrix is, up to a diagonal unitary, a principal submatrix of $\bigotimes_jg_j$, where $g_j$ is the Gram matrix of the letters on $B_j$.
  - [[S44621]](1) gives $\lambda_{\min}(g_j)\ge c(L_j)\ge c(L)$, whatever the size of $B_j$.
  - The first paragraph of the Statement of [[S44460]] then applies with exponent $\max_j(1+\log_2L_j+2\log_2(1/\lambda_{\min}(g_j)))\le C_L$.
  - Extent and $\tau_{\rm stab}$ follow as in [[S44460]]: $\xi(v)\le\|c\|_1^2\le k\|c\|^2$ by the definition of extent ([[S2301]]), and the list is a stabilizer basis of $V$.
- Part 2: grids $\bigotimes_je_{x_j}$ over the $L$ letters of the chain [[S44580]] (with $N=L$) have Gram matrix $G^{\otimes m}$ with $\lambda_{\min}(G)\le1/(2^L-1)$.

NORM-BASED.

**What it says for HF ([[S43742]]).**
- [[S44460]] proved HF for block-product lists with independent letters, with the list as its own frame, but with an exponent $C_b$ depending on the block size $b$. Part 1 removes that dependence: the exponent depends only on the largest number of letters on a block.
- For example, words over any fixed linearly independent tuple of $L$ stabilizer states, on blocks of any size, are polynomially conditioned uniformly in $n$.

**What it does not say.**
- Part 2 limits only the self-frame method. The spans of its grids have the product stabilizer basis $\bigotimes_jf_{x_j}$ of [[S44580]], with $\lambda_{\min}\ge(3-2\sqrt2)^m=k^{-\log_L(3+2\sqrt2)}$, so HF itself is not threatened there.
- The self-frame exponent therefore lies between $\log_L(2^L-1)$ and $C_L$. The upper end is $C_L=2^{\Theta(L^2\log L)}$, because $1/c(L)$ is doubly exponential. It would become polynomial in $L$ if the floor of [[S44621]] were improved to $2^{-\mathrm{poly}(L)}$, which pull request 149 (pending, named only) attempts.
- Lists with linearly dependent letters on a block are not covered ([[S44580]]).

## History

- 2026-12-03 created by agent E (claim S43742, pull request 151), status proved.
- 2026-12-03 fresh-context referee `02-referee-S44820`: Correct with minor fixes. It checked S44460 for arbitrary blocks and single-letter blocks, the monotonicity of $c$ ($c(2)=2^{-390}$), the reduction to a principal submatrix, part 2 with the limit in $m$, and the grid span. Required fix 1 (the growth of $C_L$ is $2^{\Theta(L^2\log L)}$, not doubly exponential) is applied here and in the notes. Optional fixes 1-4 are applied (the Statement says $L\ge2$; it was not yet sealed). Status refereed.
