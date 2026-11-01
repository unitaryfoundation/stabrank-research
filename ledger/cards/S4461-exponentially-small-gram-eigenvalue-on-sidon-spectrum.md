---
id: S4461
aliases: [S4461]
kind: theorem
title: Exponentially small lambda_min on a Sidon spectrum with peak exactly s - the Z4 and real chains
status: refereed
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4460]
assumes: []
concludes: []
related: [S1365, S1710, S2300, S2385]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T03.md]
superseded_by:
tags: [gram, conditioning, sidon, chain, barrier, full-support, round39]
lean:
statement_sha: 375cd7e024475540
---

## Statement

(1) For $L\ge1$ let $B_k=i^{x_1+\dots+x_{k-1}-x_k}$ on $\mathbb F_2^L$, $1\le k\le L$. The $B_k$ are orthonormal, the list $F=(1,B_1,\dots,B_L)$ of $s=L+1$ phases is linearly independent, $\lambda_{\min}(G(F))=1-\sqrt{1-2^{-L}}\le2^{-(s-1)}$, $K_{\mathrm{span}F}(x)=s$ for every $x$ (S4460), and the exponent vectors of $F$ form a Sidon set in $\mathbb Z_4^L$. (2) For $L\ge1$, on blocks $(u_k,v_k)$, let $B^{(k)}_{ab}=(-1)^{(u_k+a)(v_k+b)}$, $\psi_k=\prod_{i\le k}B^{(i)}_{00}$. The list of $1$ and the $\psi_{k-1}B^{(k)}_{ab}$, $(a,b)\ne(0,0)$, $k\le L$, consists of $s=3L+1$ linearly independent real quadratic phases on $\mathbb F_2^{2L}$, with $\lambda_{\min}\le4^{-L}/(2-4^{-L})$, $K\equiv s$, and spectrum a Sidon set in the $\mathbb F_2$-space of quadratic forms mod constants. (3) Consequently $\Lambda(s):=\inf\lambda_{\min}\le2^{-(s-1)}$ over independent lists of $s$ phases, so the inequality $n\le\log_2(s/\lambda_{\min})$ cannot yield more than a linear bound through any uniform lower bound on $\lambda_{\min}$, and no such bound holds under a hypothesis of minimal additive energy.

## Description

The identity is $1=\alpha i^x+\beta(-i)^x$, $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2$, iterated along $\psi_k=i^{x_1+\dots+x_k}$: $1=\alpha^L\psi_L+\beta\sum_k\alpha^{k-1}B_k$. So the constant function is $2^{-L/2}$-close to the span of $L$ orthonormal phases. Real form: $\sum_{a,b}(-1)^{(u+a)(v+b)}=2$, iterated. It answers the question whether $\lambda_{\min}$ can be superpolynomially small: yes, exponentially, with $G-I$ an arrow matrix of norm $\sqrt{1-2^{-L}}$. The note Fact 5 of the round 39 brief, that only additive structure makes $G$ ill-conditioned, is false as stated. Improves the exponent $-1.77$ of S1365(i) for lists, though these bases are not claimed lattice-maximal. Ill-conditioning is a property of the list, not the span: $V$ has an orthonormal basis of phases $e_0=1$, $e_k=\psi_{k-1}(-1)^{x_k}$.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Section 5. Exact cases $L=1,2$: $\lambda_{\min}=0.293,\ 0.134$.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T03.md`): Correct. Arrow Gram matrix, the orthonormal bases of unimodular functions, both Sidon proofs and the test vector norm $2-4^{-L}$ all recomputed. Chains exist for every $s\ge2$, and $s=1$ is trivial. |
