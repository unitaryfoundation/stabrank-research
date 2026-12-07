---
id: S46981
aliases: [S46981]
kind: proposition
title: Spark limits of the local-closure method - low-degree character spans of m^((2+o(1)) log2 m) stabilizer states pass every restriction-plus-Cramer test at error 2^(-m^2), but every family of at most (1-o(1)) m^3/(16 log2^2 m) stabilizer functions has a {0,+-1} relation on at most K_m points
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44741-certificate-height
uses: [S0001, S41585, S46980]
assumes: []
concludes: []
related: [S44741, S44740, S46982]
proofs: [attacks/auto-S44741-certificate-height/01-agent-height.md#2-barrier-for-the-local-closure-and-why-it-stops-at-m3]
referees: [attacks/auto-S44741-certificate-height/03-referee-S46981.md]
superseded_by:
tags: [T-state, approximate-rank, integrality, error-ladder, barrier, reed-muller]
lean:
statement_sha: 939b5ff32d68dfdf
---

## Statement

Notation of [[S46980]]: $\tau_m$, $W$, $V_K(W)$, $K_m$. The spark of $W$ is the least support size of a nonzero $\lambda$ with $\sum_x\lambda_xs(x)=0$ for all $s\in W$.

1. If $\mathrm{spark}(W)>K$ then $V_K(W)$ is the whole space.
2. Let $W_r=\mathrm{span}\{(-1)^{a\cdot x}:a\in\mathbb F_2^m,|a|\le r\}$, a span of $\sum_{j\le r}\binom mj$ stabilizer states. Every nonzero $\lambda\in\mathbb C^{\mathbb F_2^m}$ orthogonal (bilinearly) to $W_r$ has $|\mathrm{supp}\,\lambda|\ge2^{r+1}$, with equality for some $\lambda$ when $r<m$.
3. With $r=\lceil\log_2K_m\rceil$: $T^{\otimes m}\notin W_r$, $\dim W_r\le m^{(2+o(1))\log_2m}$, and no restriction to a point set followed by the Cramer bound of [[S41585]](2) certifies $\mathrm{dist}(T^{\otimes m},W_r)>2^{-m^2}$. Yet a single relation of $W_r$ (a character of degree $r+1$) certifies $\mathrm{dist}(T^{\otimes m},W_r)\ge2^{-5m/2}$ through [[S41585]](1).
4. If $s\ge1$ and $\binom{2^m}s>(2s+1)^{2R}$, every family of $R$ functions with values in $\{0,\pm1,\pm i\}$ has a nonzero relation with entries in $\{0,\pm1\}$ on at most $2s$ points. In particular every family with $R\le(1-o(1))\,m^3/(16\log_2^2m)$ has a relation on at most $K_m$ points.

## Description

What it says. The local-closure test of [[S46980]] can be defeated only by families whose short relations are absent (spark) or all balanced against $\tau_m$. Spark families exist with quasi-polynomially many states (item 3), so the test cannot give a superquadratic bound at error $2^{-m^2}$ that holds for families of every size; note that these families are far larger than the $m^{2+\epsilon}$ states of [[S44741]], so item 3 does not block E$_2$ itself. Items 3 and 4 hold for all large $m$ (they need $r<m$ and the asymptotics of $K_m$). Below about $m^3/\log^2m$ states, however, short relations always exist (item 4). So in the range $m^{2+\epsilon}\le R\le m^3/(16\log_2^2m)$ the test fails only if every short relation is balanced, and whether such a family exists is open. Item 3 also shows that the weak link is Cramer's rule, not integrality: one full certificate on all $2^m$ points works where every restricted one fails. [[S46982]] measures that freedom.

Proof sketch. (1) Independent point vectors on every set of at most $K$ points. (2) Induction on $m$, splitting by the last coordinate into $\lambda^{(0)}\pm\lambda^{(1)}$; the extremal relation is the convolution $\prod_{j\le r+1}(\delta_0-\delta_{e_j})$; this is the minimum distance of the dual Reed-Muller code, read over $\mathbb C$. (3) Item 1, [[S46980]](3), and the Fourier coefficients $(1+\zeta)^{m-|a|}(1-\zeta)^{|a|}\ne0$ of $\tau_m$. (4) Pigeonhole on the sums $\sum_{x\in A}v_x\in\mathbb Z[i]^R$ over $s$-sets $A$; with $s=\lfloor K_m/2\rfloor$.

## Evidence

`attacks/auto-S44741-certificate-height/01-agent-height.md#2-barrier-for-the-local-closure-and-why-it-stops-at-m3`; hand check of item 2 at $m=2$, $r=0,1$.

## History

- 2026-12-07 created by agent B (claim PR 205).
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`03-referee-S46981.md`): all four items re-derived (characters are scaled stabilizer states, $(-1)^{a\cdot x}=2^{m/2}\langle x|H^{\otimes m}|a\rangle$). Remarks applied in the Description: items 3 and 4 hold for large $m$ (they use $r<m$), and the barrier of item 3 concerns quasi-polynomial families, so it does not block E$_2$ at $m^{2+\epsilon}$ states.
