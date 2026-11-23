---
id: S36820
aliases: [S36820]
kind: lemma
title: Fourier-sparse UC - a sum of r+1 functions invariant under codimension-tau subspaces, cancelled on a flat by N stabilizer pieces of invariance dimension at most D-tau-G, vanishes once G > Lambda(N) - 4 + log2(r+1)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S2303, S35820, S36660]
assumes: []
concludes: []
related: [S36473, S36475, S36821, S35822, S36093]
proofs: [attacks/round55-beyond-linear/11-polynomial-gap.md]
referees: [attacks/round55-beyond-linear/13-referee-11.md, attacks/round56-milestone/10-referee-foundations.md]
superseded_by:
tags: [uncertainty-principle, random-restriction, Fourier, invariance, cleaning, G1, NORM-BASED, second-layer]
lean:
statement_sha: e0eb54590954a2d8
---

## Statement

Let $\Lambda(N)=8+\log_2N+12\sqrt{s_N\log_2(2s_N)}$ with $s_N=N\,2^{1+\sqrt{2\log_2(16N)}}$ (as in S36660). Let $W\subseteq\mathbb F_2^n$ be an affine subspace of dimension $D$ with direction space $V_W$, and let $\tau\ge0$, $r\ge0$, $N\ge1$, $G\ge1$ be integers. Let $f=\sum_{i=0}^rh_i$, where each $h_i:W\to\mathbb C$ satisfies $h_i(x+v)=h_i(x)$ for all $x\in W$ and $v\in L_i$, for a subspace $L_i\le V_W$ of codimension at most $\tau$. For $1\le j\le N$ let $g_j=\psi_j\mathbf 1_{P_j}$, with $P_j\subseteq W$ a nonempty affine subspace and $\psi_j$ a stabilizer phase function on $P_j$ such that $\dim\{v\in V_{P_j}:\psi_j(x+v)=\psi_j(x)\ \forall x\in P_j\}\le D-\tau-G$. If $f+\sum_{j=1}^Nc_jg_j=0$ on $W$ for some $c_j\in\mathbb C$, and $G>\Lambda(N)-4+\log_2(r+1)$, then $f=0$ on $W$.

## Description

UC (S36475, S36660(a)) with a Fourier-sparse function in place of a constant. Proof (NORM-BASED via S2303(2)). Fix a uniformly random subspace $V_X\le V_W$ of dimension $x=\tau+G-3-\lceil\log_2N\rceil$. By Lemma R1 of S36660, with probability $\ge\frac12$ it meets every radical trivially and every restricted piece has radical $\le\rho-1$, where $\rho=\lceil\sqrt{2\log_2(16N)}\rceil+1$. Fix such a $V_X$. On every coset $X$ of $V_X$ two things hold. First, the Walsh transform of $f|_X$ lives on $\bigcup_i(L_i\cap V_X)^\perp$, a set of size $\le(r+1)2^\tau$. Second, by S35820(c) the transform of each $g_j|_X$ is a stabilizer function on a flat of codimension $\le\rho-1$, hence a combination of $\le2^{\rho-1}$ full-support $\mathbb Z_4$-phases. So if $f|_X\ne0$, S2303(2) gives $(r+1)2^\tau\ge2^x/\mathcal B(s_N)$, which contradicts the choice of $x$. One good $V_X$ serves every coset, so $f=0$ on $W$.

What is new against S36660: the cancelled side may be any sum of $r+1$ functions with large invariance, at a cost of only $\tau+\log_2(r+1)$ in the dimension of the subflat. This is the tool that removes the factor $3^k$ from the gap trichotomy S36473 (see S36821). The special case $r=\tau=0$, $f=\lambda$ is Theorem R of S36660 without the face step. Dependence: Lemma R1 is proved in `06-referee-01.md` §1.6 and has no independent referee yet.

## Evidence

`attacks/round55-beyond-linear/11-polynomial-gap.md`, Section 1.2 (Lemma Q, proof, checks).

## History

- 2026-11-22 created in round 55 by line 11.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/13-referee-11.md, attacks/round56-milestone/10-referee-foundations.md (fixes listed there).
