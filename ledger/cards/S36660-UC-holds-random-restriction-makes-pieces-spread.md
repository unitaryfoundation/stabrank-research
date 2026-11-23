---
id: S36660
aliases: [S36660]
kind: theorem
title: UC holds - cancelling a nonzero constant on the weight-2 part of a flat by N stabilizer pieces of invariance codimension at least G forces G <= N^(1/2+o(1)); at a top term the gap trichotomy leaves only rate or padding
status: refereed
priority: high
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S2303, S35820, S36473]
assumes: []
concludes: []
related: [S36475, S36477, S36661, S36093, S35822, S36474, S36476]
proofs: [attacks/round55-beyond-linear/06-referee-01.md]
referees: [attacks/round55-beyond-linear/09-referee-UC.md, attacks/round56-milestone/10-referee-foundations.md]
superseded_by:
tags: [W-state, product, cleaning, alignment, G1, G2, uncertainty-principle, random-restriction, NORM-BASED, second-layer]
lean:
statement_sha: 29f59afb77dd800d
---

## Statement

Let $\Lambda(N)=8+\log_2N+12\sqrt{s_N\log_2(2s_N)}$ with $s_N=N\,2^{1+\sqrt{2\log_2(16N)}}$ for $N\ge1$ (so $\Lambda(N)=N^{1/2+o(1)}$). (a) Let $C\subseteq\mathbb F_2^n$ be an affine subspace of dimension $D$, $I$ a set of coordinates with $\dim\pi_I(C)\ge2$, $G\ge1$ an integer, $\lambda\in\mathbb C\setminus\{0\}$, and for $1\le j\le N$ let $g_j=\psi_j\mathbf 1_{P_j}$ with $P_j\subseteq C$ a nonempty affine subspace and $\psi_j$ a stabilizer phase function on $P_j$ such that $\dim\{v\in V_{P_j}:\psi_j(x+v)=\psi_j(x)\ \forall x\in P_j\}\le D-G$. If $\lambda+\sum_{j=1}^Nc_jg_j=0$ at every point of $C$ with at least two ones in $I$, for some $c_j\in\mathbb C$, then $G\le\Lambda(N)$. In particular the conclusion of S36475 holds with $\nu(G)=\min\{N\ge1:\Lambda(N)\ge G\}=G^{2-o(1)}$. (b) In the setting and notation of S36473, with $K=|T|$: if $\lfloor(p-1)/3^k\rfloor>\Lambda(K)$, then (A) or (B) of S36473 holds.

## Description

Proves Conjecture UC (S36475) of round 55, line 01, NORM-BASED through the uncertainty principle S2303(2). Proof of (a): pass to a codimension-2 face $W=C\cap\{x_k=x_l=1\}$ inside the weight-$\ge2$ set, where the identity holds everywhere and (S35820(a),(b)) every piece has radical of dimension $\le\dim W-G+5$. Restrict to a uniformly random subflat $X\subseteq W$ of dimension $x=G-7-\lceil\log_2N\rceil$. Lemma R1: a random $x$-dimensional subspace meets a fixed subspace $R$ nontrivially with probability $\le2^{\dim R+x-\dim W}$, and the restriction of a symmetric bilinear form to $V_P\cap V_X$ (when this meets the radical trivially) has radical of dimension $\ge r$ with probability $\le4\cdot2^{-\binom r2}$ (count totally isotropic $r$-spaces). With $r=O(\sqrt{\log N})$ and a union bound, some $X$ makes every restricted piece spread (radical $\le r-1$); then the Walsh transform turns $\lambda\mathbf 1_X$ into $\lambda2^x\delta_0$, a combination of $\le N2^{r-1}$ full-support $\mathbb Z_4$-phases (S35820(c),(d)), and S2303(2) gives $x\le12\sqrt{s\log_2 2s}$. Only $\dim\pi_I(C)\ge2$ of S36475's projection hypothesis is needed. (b): case (C) of S36473 is an instance of (a) with $G=G_k$ and at most $K-1$ pieces. So at a locally maximal term, for $3^k\lesssim p/K^{1/2+o(1)}$, a block-directed Pauli fixes $k+1$ terms or the term is padded by fewer than $k$ terms: gaps G1 and G2 of round 54 at top terms reduce to padding. Dual form: $\delta_0$ on $\mathbb F_2^n$ as a combination of $N$ stabilizer functions supported on flats of dimension $\ge g$ needs $g\le\Lambda(N)$, extending S2303(3) ($g=n$). Why the middle class of S36093 was an obstacle there: it sits next to super-aligned pieces of invariance up to $D$; the trick needs a uniform invariance gap, which S36473(f) supplies. Consequences: NP alone implies the round-55 target (S36661); unconditionally only rate 2 at top terms (a linear constant).

## Evidence

`attacks/round55-beyond-linear/06-referee-01.md`, Section 1.6 (Lemma R1, Theorem R, checks, Corollary R2).

## History

- 2026-11-22 created in round 55 by referee 06 (of line 01).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/09-referee-UC.md, attacks/round56-milestone/10-referee-foundations.md (fixes listed there).
