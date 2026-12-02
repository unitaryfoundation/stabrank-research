---
id: S43701
aliases: [S43701]
kind: theorem
title: CAP_poly holds on permutation-orbit spans - span of the S_n-orbit of one stabilizer state captures at most 2^24 d^9 F^n
status: refereed
date: 2026-12-02
round: attacks/auto-S42940-symmetric-capture
uses: [S0001, S0040, S43700]
assumes: []
concludes: []
related: [S42940, S41673, S41819, S43703]
proofs: [attacks/auto-S42940-symmetric-capture/README.md#03-orbit-spans]
referees: [attacks/auto-S42940-symmetric-capture/referees.md#01-referee-s43700-s43702]
superseded_by:
tags: [T-state, capture, approximate-rank, symmetric-subspace]
lean:
statement_sha: 6a5eecef3ffd21f2
---

## Statement

Let $F=\cos^2(\pi/8)$ and $t_n=|T\rangle^{\otimes n}$. For every $n\ge1$ and every $n$-qubit stabilizer state $s$, let $W=\mathrm{span}\{\pi s:\pi\in S_n\}$, where $\pi$ permutes the qubits, and $d=\dim W$. Then
$$\|P_Wt_n\|^2\le2^{24}\,d^9F^n.$$

## Description

This is the conjecture CAP_poly ([[S42940]]) with $A=2^{24}$ and $C=9$, restricted to the class of permutation-orbit spans. The constants are not optimised.

The proof:
- Since $t_n$ is symmetric, $P_Wt_n$ lies in $W\cap\mathrm{Sym}^n=\mathbb C\,\Pi_{\rm sym}s$.
- If $s$ has a component of total spin $n/2-J$, then $d\ge\binom nJ/(n+1)$ by Schur-Weyl.
- For $J>n/64$ the bound is trivial.
- For $J\le n/64$, [[S43700]] puts $s$ in the form $|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$ with $|R|=r\le8J$. Then $\Pi_{\rm sym}s$ lies in the span of the $\sigma$-basis Dicke states of weight at most $r$ or at least $n-r$, and Cauchy-Schwarz gives a capture of at most $2(r+1)\binom nrF^n\le1536\,d^9F^n$.

The theorem says nothing about general spans: a $d$-dimensional stabilizer span need not be permutation-invariant, and symmetrising it can multiply its dimension by up to $n!$. The census [[S43703]] shows that the simpler route through the orbit weight $d\|\Pi_{\rm sym}s\|^2\ge1$ fails.

## Evidence

`attacks/auto-S42940-symmetric-capture/README.md#03-orbit-spans` (Theorem 7), with Lemmas 2, 3 and 5 of section 01.

## History

- 2026-12-02 proved by agent D (claim PR #120, ids S43700-S43739).
- 2026-12-02 refereed Correct (`attacks/auto-S42940-symmetric-capture/referees.md#01-referee-s43700-s43702`); status set to refereed.
