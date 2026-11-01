---
id: S4480
aliases: [S4480]
kind: theorem
title: three-bit splitting of Sym for full-support phases - S_fs(n) <= 2 S_fs(n-2), S_fs(3a+m) <= 2^a S_fs(a+m)
status: refereed
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0300]
assumes: []
concludes: []
related: [S0330, S0335, S4481, S4482, S4489]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T07.md]
superseded_by:
tags: [full-support, spanning, upper-bound, symmetric, round39]
lean:
statement_sha: 1c34b20bb32b1011
---

## Statement

A phase on $\mathbb F_2^n$ is $\phi(x)=c\,i^{x^TAx}$, $x\in\{0,1\}^n$, $A$ a symmetric integer matrix, $c\ne0$; a real phase is $c(-1)^{p(x)}$, $p\in\mathbb F_2[x]$ of degree at most 2. For a subspace $U$ of functions on $\mathbb F_2^n$ let $S_{\mathrm{fs}}(U)$ be the least $r$ with $U$ contained in the span of $r$ phases, $S^{\mathbb R}_{\mathrm{fs}}(U)$ the same with real phases, and $S_{\mathrm{fs}}(n)=S_{\mathrm{fs}}(\mathrm{Sym}_n)$, $S^{\mathbb R}_{\mathrm{fs}}(n)=S^{\mathbb R}_{\mathrm{fs}}(\mathrm{Sym}_n)$ with $\mathrm{Sym}_n$ as in S0300. Let $\mathbf 1^n_w$ be the indicator of the layer of weight $w$, zero for $w\notin[0,n]$.

Let $n\ge3$, $x=(a,b,c',z)$ with $z\in\mathbb F_2^{n-3}$, $y=a\oplus b\oplus c'$, $q=ab\oplus ac'\oplus bc'$, $\pi(x)=(y,z)\in\mathbb F_2^{n-2}$, and for $g$ on $\mathbb F_2^{n-2}$ put $\Omega_+g=g\circ\pi$, $\Omega_-g=(-1)^qg\circ\pi$. Then:

1. $|x|=|\pi(x)|+2q$ as integers.
2. For every integer $w$, $\mathbf 1^n_w=\frac12\Omega_+(\mathbf 1^{n-2}_w+\mathbf 1^{n-2}_{w-2})+\frac12\Omega_-(\mathbf 1^{n-2}_w-\mathbf 1^{n-2}_{w-2})$.
3. For every $t\in\mathbb C$, the function $t^{|x|}$ on $\mathbb F_2^n$ equals $\frac{1+t^2}2\Omega_+(t^{|\cdot|})+\frac{1-t^2}2\Omega_-(t^{|\cdot|})$.
4. $\Omega_\pm$ send phases to phases and real phases to real phases.
5. $S_{\mathrm{fs}}(n)\le2S_{\mathrm{fs}}(n-2)$ and $S^{\mathbb R}_{\mathrm{fs}}(n)\le2S^{\mathbb R}_{\mathrm{fs}}(n-2)$ for $n\ge3$. Hence $S_{\mathrm{fs}}(3a+m)\le2^aS_{\mathrm{fs}}(a+m)$ for $a+m\ge1$, and likewise for $S^{\mathbb R}_{\mathrm{fs}}$.

## Description

A carry-save full adder. Three bits of weight 1 become a sum bit $y$, linear, and a carry bit $q$, quadratic, with $a+b+c'=y+2q$. The carry cannot go into a second adder (degree 4), so it is removed by the two values of $(-1)^q$: a factor 2 for each two variables removed. It is the full-support counterpart of the five-qubit splitting [[S0330]], which pays 3 for each four qubits but needs non-full-support stabilizer states.

Proof: item 1 by the four values of $a+b+c'$; item 2 by evaluation, on $q=0$ the right side is $\mathbf 1^{n-2}_w(\pi x)$ and on $q=1$ it is $\mathbf 1^{n-2}_{w-2}(\pi x)$; item 3 by multiplying item 2 by $t^w$ and summing; item 4 since a phase composed with a linear map is a phase; item 5 from items 2 and 4.

Checks: $n=3$, $w=1$ gives $\mathbf 1[q=0]\mathbf 1[y=1]$; $n=5$, $w=2$ at $11000,11110,00000,10010$ gives $1,0,0,1$.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 1.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T07.md`): Correct. Items 1-3 checked on all $(a+b+c',q)$ cases, including $t=0$, out-of-range $w$, $n=3$. Item 4 by mod-4 congruence. Step count for the iteration holds: current $n\ge a+m+2\ge3$. |
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L04-report.md`.
