---
id: S4547
aliases: [S4547]
kind: proposition
title: The superspace conditioning number tau(V) bounds extent and peak, and is stable under tensor products and sums over independent blocks
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S2301, S4460, S4540]
assumes: []
concludes: []
related: [S4509, S4541, S4542, S4543, S4545, S4451]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U02.md]
superseded_by:
tags: [gram, conditioning, phase-basis, superspace, definition, round40]
lean:
statement_sha: 41c5f123ef369a2b
---

## Statement

For a space $V$ of functions on $\mathbb F_2^n$, let $\tau(V)=\min\dim W/\lambda^*(W)$, over spaces $W\supseteq V$ with a basis of phases, with $\lambda^*$ as in S4540. Then:

1. Every $v\in V$ has $\xi(v)\le\tau(V)\|v\|^2$, and $K_V(x)\le\tau(V)$ for all $x$, with $K_V$ as in S4460.
2. $\tau(V_1\otimes V_2)\le\tau(V_1)\tau(V_2)$ for spaces on independent blocks.
3. Let $V_1,\dots,V_q$ live on independent blocks, and let $W_i\supseteq V_i+\mathbb C1$ have a phase basis $P_i\ni1$ of Gram least eigenvalue at least $\lambda$. Then the union of the $P_i$, with $1$ counted once, is a phase basis of $\sum_iW_i$ with Gram least eigenvalue at least $\lambda/(2q)$.

## Description

S4541 shows that $\lambda^*(V)$ is the wrong target: it can be $2^{-s/2}$ with $\tau(V)\le s+1$. So the working form of the conditioning programme of round 40 is $\tau(V)\le2^{s^c}$, $c<\frac12$, for spans of $s$ phases. That would suffice for the main line. Whether $\tau(V)$ is bounded by a function of $\xi_V$ and $s$ is open.

Values: chain of S4461, $\tau=s$; S4541, $\tau\le s+1$; gadget of S4532, $64\le\tau\le70.51$; its tensor powers, $\tau\ge s^{2.137}$; down-sets, $\tau\le s^3$ (S4543); product phases, $\tau\le2s^{O(\log s)}$ (S4545).

Proof. (1): for a phase basis $(p_j)$ of $W$ with Gram eigenvalue $\lambda$ and $v=\sum c_jp_j$, $\|c\|_1^2\le\dim W\|c\|^2\le\dim W\|v\|^2/\lambda$. Then $\xi(v)\le\|c\|_1^2$ and $|v(x)|\le\|c\|_1$. (2): Kronecker products. (3): the mean-zero parts $f_i$ of a combination are orthogonal, with $\|f_i\|^2\ge\lambda(\|c_i\|^2+|m_i|^2)$, where $m_i$ is the coefficient of $1$ forced in $W_i$. And $|c_0|^2\le2|\mu|^2+2q\sum|m_i|^2$ with $\mu$ the mean. This is the conditioned form of the gluing of S4451.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 7 (table, Prop 7.1).

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U02.md`): Correct. (1) by Cauchy-Schwarz on coefficients and S4460(a). (2) by Kronecker Gram. (3): inequality chain rechecked, using $\lambda\le1$ from the unit diagonal. Test $q=2$, means of modulus $2^{-1/2}$: true $0.219$, bound $0.073$
