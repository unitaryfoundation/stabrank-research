---
id: S44180
aliases: [S44180]
kind: theorem
title: n-independent stabilizer frames for lists of bounded block entanglement - k stabilizer states with total entanglement at most W across the blocks of one partition into blocks of at most l qubits lie in the span of at most 2^(2W + 4XY) unit stabilizer states with Gram eigenvalues in (1/2, 3/2), X = 4^(l+1) log2(2k), Y = log2(l k (W+1) X); quasi-polynomial in k when W = O(log^2 k)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-entangled-frames
uses: [S0001, S2301, S40887, S43900]
assumes: []
concludes: []
related: [S43742, S43860, S43901, S39565, S42120, S43822]
proofs: [attacks/auto-S43742-entangled-frames/README.md#01-entangled-frames]
referees: [attacks/auto-S43742-entangled-frames/referees.md#02-referee-s44180]
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, gram, entanglement, block-product, NORM-BASED]
lean:
statement_sha: d11b15c1554c1289
---

## Statement

Let $\ell\ge1$, let $\mathfrak B$ be a partition of $[n]$ into nonempty blocks of at most $\ell$ qubits, and let $W(s)$, $\theta_\ell$ and $d_\ell(k)$ be as in [[S43900]]. Fix an integer $W\ge0$. For $k\ge1$ let $M$ be the least integer $M\ge2$ with $M\ge2+2\log_2k+4W+2d_\ell(k)\log_2(\ell k(W+M)+1)$. Let $s_1,\dots,s_k$ be $n$-qubit stabilizer states with $W(s_i)\le W$, let $C$ be an $n$-qubit Clifford unitary, and let $V=\mathrm{span}\{Cs_1,\dots,Cs_k\}$. Then there is a family $U$ of unit stabilizer states with $V\subseteq\mathrm{span}\,U$, every eigenvalue of the Gram matrix $G(U)$ in $(\frac12,\frac32)$, and
$$|U|\le k\,2^{2W}\big(\ell k(W+M)+1\big)^{d_\ell(k)}\le2^{M/2-1},\qquad M\le4W+\lceil8XY\rceil,$$
where $X=4^{\ell+1}\log_2(2k)$ and $Y=\log_2(\ell k(W+1)X)$. So $\log_2|U|\le2W+4XY$, independent of $n$. Every $v\in V$ has $\xi(v)\le2|U|\,\|v\|^2$, and $\tau_{\rm stab}(V)\le2|U|$ ([[S40887]]).

## Description

Proof (`README.md#01-entangled-frames`).
- **Factoring.** A stabilizer state factors off every block where its entanglement is zero, so each term is block product outside its at most $W$ entangled blocks.
- **Clustering.** Clusters start with their entangled blocks as active set. Two clusters merge while they differ on fewer than $M$ blocks outside both active sets. A final cluster of $c$ terms has at most $cW+(c-1)(M-1)$ active blocks.
- **Inside a cluster.** [[S43900]] on those blocks, at most $\ell k(W+M)$ qubits, gives an orthonormal frame of size $2^{2W}(\ell k(W+M)+1)^{d_\ell(k)}$.
- **Across clusters.** Frame vectors of distinct clusters differ, outside both active sets, on at least $M$ blocks where both are product with non-proportional stabilizer letters, so they overlap by at most $2^{-M/2}$.
- **Conclusion.** Gershgorin gives $\|G(U)-I\|<\frac12$.

NORM-BASED.

**What it says.** This is HF ([[S43742]]) for lists of bounded block entanglement, with a quasi-polynomial bound when $W=O(\log^2k)$ at fixed $\ell$: then $|U|$ and $1/\lambda_{\min}$ are $2^{O(\log^2k)}$. [[S43900]] alone gives $2^{2W}(n+1)^{4^{\ell+1}\ln k}$, which grows with $n$. The class contains terms made from product stabilizer states by at most $g$ two-qubit Clifford gates each, with $W\le4g$ for every partition, each term with its own circuit, up to one global Clifford.

With $W=0$ this is the block-product case, which PR 130 (S44100, pending, named only) treats with the better constant $2^{\ell+1}+2$ in place of $4^{\ell+1}$. The quasi-polynomial frame conjecture HF_qp is S44101 of the same pull request, and its reduction to [[S39565]] is S44102.

**Limits.** Lists in which every partition into small blocks leaves some term with $W$ much larger than $\log^2k$ are not covered. By [[S43900]] this includes every list without heavy Paulis.

## Evidence

`attacks/auto-S43742-entangled-frames/README.md#01-entangled-frames`.

## History

- 2026-12-03 created by agent E (claim S43742, pull request 132), status proved.
- 2026-12-03 refereed: Correct, no required fixes (fresh-context referee, `02-referee-S44180`); optional clarifications 1-4 applied to the proof. Status refereed.
