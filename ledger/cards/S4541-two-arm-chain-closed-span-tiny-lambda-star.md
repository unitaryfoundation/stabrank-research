---
id: S4541
aliases: [S4541]
kind: theorem
title: Two-arm chain - a span of s phases whose only phase basis has least Gram eigenvalue 2^(-s/2), and every stabilizer basis is as bad, while one extra dimension gives an orthonormal phase basis
status: refereed
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S2301, S3505, S4540, S4461]
assumes: []
concludes: []
related: [S4460, S4462, S4509, S4498, S4544, S4547]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U01.md]
superseded_by:
tags: [gram, conditioning, phase-basis, closed-span, barrier, chain, full-support, round40]
lean:
statement_sha: 37dbc3686f4faa8e
---

## Statement

On $\mathbb F_2^L$ let $\psi_k=i^{x_1+\dots+x_k}$, $\psi_0=1$, $B_k=\psi_{k-1}(-i)^{x_k}$, $e_0=1$, $e_k=\psi_{k-1}(-1)^{x_k}$, $A_L=\mathrm{span}(B_1,\dots,B_L)$, $C_L=\mathrm{span}(1,B_1,\dots,B_L)$. On $\mathbb F_2^L\times\mathbb F_2^L$ with variables $(x,y)$ let $V_L=A_L(x)+A_L(y)$, $F_L=\{B_k(x),B_k(y)\}_{k\le L}$, $W_L=C_L(x)+C_L(y)$, $\sigma=B_1(x)-B_1(y)$, and $s=2L$. With $\lambda^*$ as in S4540:

1. $\dim V_L=s$, and the Gram matrix of $F_L$ has eigenvalues $2^{-L}$, $2-2^{-L}$, and $1$ with multiplicity $2L-2$.
2. The phases in $V_L$ are exactly the $s$ elements of $F_L$, up to scalars. So $F_L$ is the only phase basis of $V_L$, and $\lambda^*(V_L)=2^{-L}=2^{-s/2}$.
3. Every stabilizer state in $A_L$ is a multiple of some $B_k$. The stabilizer rays in $V_L$ are exactly those of $F_L$ and $\sigma$, whose support is $\{x_1+y_1=1\}$. Every stabilizer basis of $V_L$ has least Gram eigenvalue at most $2^{1-L}$.
4. $(1,e_k(x),e_k(y))_{k\le L}$ is an orthonormal phase basis of $W_L$, $\dim W_L=s+1$, $V_L\subset W_L$, and so $\xi(v)\le(s+1)\|v\|^2$ for $v\in V_L$, in the normalisation of S2301.

Consequently no bound $\lambda^*(V)\ge2^{-s^c}$ with $c<1$ holds for all spans of $s$ phases.

## Description

This decides the conditioning question of round 40 for the span itself, negatively. The sufficient condition $\lambda^*(V)\ge2^{-s^c}$ of the round brief is false, even for product phases, and even if non-full-support stabilizer bases are allowed. The conclusion it was meant to give holds on this example through the superspace $W_L$. So the right object is a phase basis of a superspace, see S4547.

Mechanism. S4461 re-bases because its near-dependency is completed by a single phase, which therefore lies in the span. Here the two arms are orthonormal lists on independent blocks, and $1$ is at distance $2^{-L/2}$ from both, while $1\notin A_L$. The cross Gram block is rank one of norm $1-2^{-L}$. The near-dependency is $u(x)-u(y)$, with $u=P_{A_L}1=\beta\sum\alpha^{k-1}B_k$, completed by $\psi_L(x)-\psi_L(y)$, and neither phase lies in $V_L$.

Proof idea. For (3), $A_L=C_L\cap\psi_L^\perp$, and on the last bit a stabilizer state gives $h+c$, $h-ic$ with $\mathbb Eh=0$; the quotient in $\mu_4$ leaves only $h\equiv0$. For (2), $a(x)+a'(y)$ unimodular with both parts nonconstant forces both to be two-valued, the four values to fill a square, and $a$ to be $\mu+\nu\chi$ with a character $\chi$. The only character in $C_L$ besides $1$ is $(-1)^{x_1}$, so $a\propto B_1$, $a'\propto B_1$, and the square condition fails.

Tests. $L=1$: two phases, overlap $\frac12$. Unbalanced arms $L\ne L'$ have the same proof, and $\lambda_{\min}=1-\sqrt{(1-2^{-L})(1-2^{-L'})}$, which covers odd $s$. Among two independent orthonormal arms, $2^{-s/2}$ is optimal.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 2 (Lemma 2.1, Prop 2.2, Theorem 2.3, Corollary 2.4) and Section 7.

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U01.md`): Correct. Lemma 2.1, the $\mu_4$ case split of Prop 2.2, square argument, flat argument, and the test vector $n$ all recomputed. All eigenvalues and $\lVert n\rVert^2=2^{1-L}(1-2^{-L})$ hold; $L=1$ checked apart. |
