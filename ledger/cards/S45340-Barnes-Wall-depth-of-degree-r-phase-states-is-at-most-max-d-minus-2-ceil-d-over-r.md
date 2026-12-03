---
id: S45340
aliases: [S45340]
kind: theorem
title: Barnes-Wall depth of degree-r phase states - phi^(j_r(n)) u_p lies in L_n with j_r(n) = max_{d<=n}(d - 2 ceil(d/r)), which is floor(n/3) for cubics
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45100-cubic-phase-depth
uses: [S45101]
related: [S45100, S45341, S45342]
proofs: [attacks/auto-S45100-cubic-phase-depth/README.md#01-depth]
referees: [attacks/auto-S45100-cubic-phase-depth/referees.md#03-referee-s45340]
superseded_by:
tags: [lattice, phase-state, barnes-wall]
lean:
statement_sha: 3f3e104efc745558
---

## Statement

Let $\varphi=1+i$ and let $L_n$ be the Barnes–Wall lattice of [[S45101]]: $L_0=\mathbb Z[i]$ and $L_n=\{(a,a+\varphi c)/\sqrt2:\ a,c\in L_{n-1}\}$. For $r\ge1$ and $n\ge0$ put $j_r(n)=\max_{0\le d\le n}\big(d-2\lceil d/r\rceil\big)$. If $p:\mathbb F_2^n\to\mathbb F_2$ has $\mathbb F_2$-degree at most $r$, and $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$, then
$$\varphi^{\,j_r(n)}\,u_p\in L_n .$$
Moreover $j_2(n)=0$, $j_3(n)=\lfloor n/3\rfloor$, and $j_r(n)\le n(1-2/r)$ for every $r\ge2$.

## Description

**Proof** (`01-depth.md`).
- **Monomial description.** $2^{n/2}L_n$ is the $\mathbb Z[i]$-span of $\varphi^{|T|}x_T$ over $T\subseteq[n]$, where $x_T$ is the indicator of the subcube $\{x_i=1\ \forall i\in T\}$. Induction on $n$ from the recursive definition.
- **Membership test.** The $x_T$ are a basis (Möbius inversion), so $f\in2^{n/2}L_n$ iff every coefficient $c_T$ of $f$ lies in $\varphi^{|T|}\mathbb Z[i]$.
- **Expansion of a phase.** $(-1)^p=\prod_i(1-2x_{S_i})$ over the monomials of $p$. So $c_T=\sum_{I:\cup_{i\in I}S_i=T}(-2)^{|I|}$, and $2^{\lceil|T|/r\rceil}\mid c_T$.
- **Depth.** $2=-i\varphi^2$, so $\varphi^jc_T\in\varphi^{|T|}\mathbb Z[i]$ once $j\ge|T|-2\lceil|T|/r\rceil$.

**Checks.** For $r=2$ this recovers that quadratic phase states lie in $L_n$. For $n=3$ and $p=x_1x_2x_3$ it gives $\varphi|{\rm CCZ}\rangle\in L_3$, the depth found by hand in [[S45100]]'s Description.

**Use.** With BWX ([[S45100]]) this bounds the extent of phase states of low degree: [[S45342]].

**Sharpness.** $j_r(n)$ is an upper bound on the depth for each $p$. Cancellation in $c_T$ can make the true depth smaller.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45100, PR 164, run 52).
- 2026-12-03 refereed: Correct (`03-referee-S45340.md`, fresh-context referee). Hand checks at $n=1,3,4,6$; the depth bound is attained in the examples at $n=3,4,6$. The referee noted that the proof file stated $j_r(n)\le n(1-2/r)$ without $r\ge2$ (the Statement has it); the prover added the condition there.
