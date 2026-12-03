---
id: S44140
aliases: [S44140]
kind: theorem
title: Frame Renyi inequality - Psi_2(f) >= (sum_i |<s_i|f>|^2)^4 / (k (sum_ij |<s_i|s_j>|^2)^2) for any k stabilizer states, so near-orthogonal rank-k decompositions have Psi_2 >= k^(-3)/25
status: refereed
date: 2026-12-03
round: attacks/auto-S43108-low-rank-renyi-adversary
uses: [S41400]
assumes: []
concludes: []
related: [S43108, S42221, S42219, S41480]
proofs: [attacks/auto-S43108-low-rank-renyi-adversary/README.md#01-frame-renyi]
referees: [attacks/auto-S43108-low-rank-renyi-adversary/referees.md#02-referee-s44140]
superseded_by:
tags: [stabilizer-renyi, magic-monotone, rank-extent]
lean:
statement_sha: ebcab3978d6b5763
---

## Statement

Let $\Psi_2$ be the second stabilizer Renyi moment of [[S41400]]. Let $s_1,\dots,s_k$ be stabilizer states on $n$ qubits, let $f$ be a unit vector, and put $p_i=|\langle s_i|f\rangle|^2$ and $S=\sum_{i,j=1}^k|\langle s_i|s_j\rangle|^2$.
1. $\Psi_2(f)\ge(\sum_ip_i)^4/(kS^2)$.
2. If $f$ lies in the span of pairwise orthogonal $s_1,\dots,s_k$, then $\Psi_2(f)\ge k^{-3}$.
3. If $f$ lies in the span of $s_1,\dots,s_k$ with $|\langle s_i|s_j\rangle|\le\eta$ for all $i\ne j$ and $(k-1)\eta\le\frac12$, then $\Psi_2(f)\ge\frac1{25}k^{-3}$.

## Description

**Proof idea.** Write each projector as $|s_i\rangle\langle s_i|=2^{-n}\sum_P\langle s_i|P|s_i\rangle P$, sum over $i$, and apply Hölder twice. The $\ell_2$ norm of the summed sign vector is $\sqrt{2^nS}$, and its support has size at most $k2^n$. Part 1 at $k=1$ is $\Psi_2\ge F^4$ ([[S41400]](4)).

**Consequence.** On decompositions with near-orthogonal terms, the stabilizer-Renyi question [[S42221]] has degree 3. This is the threshold $1/(2s)$ case of the dichotomy in the S42219 attempt. That attempt went through the fidelity and got degree 4. Degree 3 is sharp ([[S44141]]).

So a counterexample to Renyi degree $D>3$, in particular a refutation of [[S43108]], needs strongly overlapping terms. For such terms $S\gg k$, or $\sum_ip_i\ll1$ because the Gram matrix is ill-conditioned. The rank-2 floor $\log_2(686/65)=3.3997$ of [[S41480]] comes from such a pair, at overlap $2^{-3}$.

## Evidence

`attacks/auto-S43108-low-rank-renyi-adversary/README.md#01-frame-renyi` (Theorem A, Corollary B).

## History

- 2026-12-03 proved by agent D (claim PR #131, ids S44140-S44179).
- 2026-12-03 refereed: fresh-context referee, verdict Correct (all three parts, constants included).
