---
id: S42089
aliases: [S42089]
kind: proposition
title: stabilizer nullity - one postselected stabilizer circuit on n copies of T whose output is supported in B(K,t_K) and fills the top layer up to 2^(-eps K) needs n >= (0.80264 - 3.1528 eps) K; same for sums of 2^(o(K)) ball-supported outputs
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42084-nullity-single-circuit
uses: [S42088]
related: [S42084, S42085, S42086, S42161]
proofs: [attacks/auto-S42084-nullity-single-circuit/README.md#01-nullity-bound, attacks/auto-S42084-nullity-single-circuit/README.md#02-sums-and-scope]
referees: [attacks/auto-S42084-nullity-single-circuit/referees.md#03-referee-s42089]
tags: [T-count, barrier, combinatorics, stabilizer-nullity]
statement_sha: 367bfc1ace0c5c1a
---

## Statement

Let $\nu(\psi)=K-\log_2|G(\psi)|$, where $G(\psi)$ is the group of Pauli operators (with phases in $\{\pm1,\pm i\}$) fixing the nonzero $K$-qubit vector $\psi$. Call $\psi$ an output on $n$ copies if it is, up to a nonzero scalar, the result of Clifford gates, stabilizer ancillas and Pauli postselections applied to $|T\rangle^{\otimes n}$. Let $B(K,r)=\{x:|x|\le r\}$, $L_w=\{x:|x|=w\}$, $\rho=0.46010\cdot0.42895$ and $t_K=\lfloor0.46010\lfloor0.42895K\rfloor\rfloor$ as in [[S42084]].
(1) Every output on $n$ copies has $\nu(\psi)\le n$.
(2) If $\mathrm{supp}\,\psi\subseteq B(K,r)$ and the affine hull of $\mathrm{supp}\,\psi$ has codimension $c$, then $\nu(\psi)\ge K-r-c$.
(3) If $\psi=\sum_{j\le R}\psi_j$, each $\psi_j$ an output on at most $n_K$ copies with $\mathrm{supp}\,\psi_j\subseteq B(K,t_K)$, $\log_2R=o(K)$, $n_K\le\tau K+o(K)$, and $|\mathrm{supp}\,\psi\cap L_{t_K}|\ge2^{-\varepsilon K-o(K)}|L_{t_K}|$ with $0\le\varepsilon<0.3$, then $\tau\ge1-\rho-\varepsilon/\log_2\frac1{1-\rho}$; numerically $\tau\ge0.802640-3.152835\,\varepsilon$.

## Description

Proof in `attacks/auto-S42084-nullity-single-circuit/README.md#01-nullity-bound`: (1) is monotonicity of stabilizer nullity (Beverland, Campbell, Howard, Kliuchnikov, arXiv:1904.01124), reproved there; (2) follows because the support is a union of cosets of the $X$-part of $G(\psi)$, of dimension at most $r$ by Lemma C1 of [[S42088]], inside the affine set cut out by the $Z$-part; (3) bounds the codimension by density on the top layer, $|U\cap L_t|\le(t+1)(1-t/K)^c\binom Kt$. The extension from one output to $R=2^{o(K)}$ ball-supported outputs is `attacks/auto-S42084-nullity-single-circuit/README.md#02-sums-and-scope`, item 3: the union bound costs $\log_2R$.

Reading. Combined with [[S42085]], the ball-supported route of [[S42084]] to [[S41810]] needs $\varepsilon<0.012287$ and $\tau\in[0.8026,1.6415)$. It does not cover sums whose summands leave the ball and cancel outside it, which [[S42084]] allows (nullity is not subadditive: $\nu(W_K)=K-1$).

## Evidence

`attacks/auto-S42084-nullity-single-circuit/README.md#01-nullity-bound`, Lemmas N1, N2 and the Theorem; `attacks/auto-S42084-nullity-single-circuit/README.md#02-sums-and-scope` for the window and sums.

## History

- 2026-12-02 Proved by agent B (pull request 46); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42084-nullity-single-circuit/referees.md#03-referee-s42089`), fresh-context subagent: Correct (all steps and constants rechecked; part (3) read for a family indexed by infinitely many $K$ with $\tau,\varepsilon$ fixed, as intended; `02-sums-and-scope.md` added to `proofs` for the sums). Status set to refereed.
