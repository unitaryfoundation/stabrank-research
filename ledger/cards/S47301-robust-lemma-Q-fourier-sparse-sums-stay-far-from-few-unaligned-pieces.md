---
id: S47301
aliases: [S47301]
kind: theorem
title: Robust Lemma Q - a Fourier-sparse sum stays far from every combination of few unaligned stabilizer pieces, ||f+g||^2 >= (1-2^(-kappa/2))(||f||^2+||g||^2) at threshold Lambda(N)-4+log2(r+1)+kappa
status: refereed
priority: normal
date: 2026-12-08
round: attacks/auto-S0046-robust-layer-capture
uses: [S2303, S35820, S36820, S37571]
assumes: []
concludes: []
related: [S0046, S37570, S37383, S36660, S47300]
proofs: [attacks/auto-S0046-robust-layer-capture/README.md#04-proof-s47301]
referees: [attacks/auto-S0046-robust-layer-capture/referees.md#05-referee-s47301]
superseded_by:
tags: [uncertainty-principle, capture, lower-bound, robust, NORM-BASED]
lean:
statement_sha: f4018d48920807e9
---

## Statement

Let $\Lambda(N)=8+\log_2N+12\sqrt{s_N\log_2(2s_N)}$ with $s_N=N2^{1+\sqrt{2\log_2(16N)}}$, as in [[S36820]]. Let $W\subseteq\mathbb F_2^n$ be a flat of dimension $D$, let $\tau\ge0$, $r\ge0$, $N\ge1$, $G\ge1$ be integers and $\kappa>0$ real. Let $f=\sum_{i=0}^rh_i$ on $W$, where each $h_i:W\to\mathbb C$ is invariant under translation by a subspace $L_i\le V_W$ of codimension $\le\tau$. For $j\le N$ let $g_j=\psi_j\mathbf 1_{P_j}$, where $P_j\subseteq W$ is a nonempty flat and $\psi_j$ is a stabilizer phase function on $P_j$ with $\dim\mathrm{Inv}\,\psi_j\le D-\tau-G$. If
$$G\ \ge\ \Lambda(N)-4+\log_2(r+1)+\kappa,$$
then for every $c\in\mathbb C^N$, with $g=\sum_{j\le N}c_jg_j$ and $\ell^2$ norms over $W$,
$$\|f+g\|^2\ \ge\ (1-2^{-\kappa/2})\big(\|f\|^2+\|g\|^2\big)\qquad\text{and}\qquad\|f+g\|^2\ \ge\ (1-2^{-\kappa})\|f\|^2 .$$

## Description

The robust form of Lemma Q ([[S36820]]), at the same threshold: the exact statement is the case $f+g\equiv0$. The proof fixes the random subspace $V_X$ of S36820, which never uses the identity, and on each coset compares the Walsh transforms: the aligned sum is supported on $\le(r+1)2^\tau$ frequencies, the unaligned sum is a combination of $\le s_N$ full-support $\mathbb Z_4$-quadratic phases, and the $\ell^\infty$ half of [[S2303]](2) makes their inner product at most $\theta^{1/2}$ times the product of norms, with $\theta=(r+1)2^\tau\mathcal B(s_N)2^{-x}\le2^{-\kappa}$. Written for claim [[S0046]] (robust capture of fixed Dicke layers): in the closure of [[S37383]] it bounds the near sum and the far pieces on a face by the local approximation error, where the exact closure made them vanish. NORM-BASED.

## History

- 2026-12-08 created by the S0046 claim, run 124 (PR 215).
- 2026-12-08 refereed Correct by a fresh-context referee (`05-referee-S47301.md`). Its one bookkeeping point: step 2(ii) needs the expansion of a codimension-$c$ stabilizer function into $2^c$ full-support phases, which S35820(c) does not state. That expansion is now written out in the proof, as in the refereed proof of S36820, so the card does not rest on the unrefereed [[S37570]].
