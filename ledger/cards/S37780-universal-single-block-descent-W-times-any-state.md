---
id: S37780
aliases: [S37780]
kind: theorem
title: universal single-block descent - chi(W_a (x) Phi) >= (a^2 chi(Phi))^(2/5 - o(1)) for every vector Phi, with R5 move and block reach for Phi (x) W_c
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S35821, S37382, S37384, S36660, S36900]
assumes: []
concludes: []
related: [S37385, S35504, S33303, S33306, S37781, S37782]
proofs: [attacks/round57-layer-three/04-layer-three-adversary.md]
referees: []
superseded_by: S37700
tags: [W-state, product, lower-bound, descent, cluster, NORM-BASED, third-layer]
lean:
statement_sha: 0bf22d7b8b3ebc8f
---

## Statement

Let $\Phi\ne0$ be a vector on a qubit set $S$, $C$ a block of $c$ qubits, $\psi_c=\Phi\otimes W_c$ ($W_0=0$), $K_c=\chi(\psi_c)$, $R=\chi(\Phi)$, $\pi_C(t)=\dim\pi_C(\mathrm{supp}\,t)$, and $D(K)=(\Lambda(K)+\log_2K+1)(4+2\ln K)+1$ with $\Lambda$ the (nondecreasing) threshold of [[S36660]], $\Lambda(K)=K^{1/2+o(1)}$.
(a) If $T$ is a finite set of stabilizer states with $\psi_c\in\operatorname{span}T$, $Q$ a Hermitian Pauli whose $X$-part has at least two ones in $C$, $\lambda=\pm1$, then $|T|\ge|\{t\in T:Qt=\lambda t\}|+K_{c-2}$.
(b) Every decomposition $T$ of $\psi_c$ has $\sum_{t\in T}(\pi_C(t)+1)\ge cR$.
(c) For $a\ge20$ and $K=K_a=\chi(W_a\otimes\Phi)$: $23K^2D(K)\ge a^2R$. Hence for every $\epsilon>0$ there is $C_\epsilon$ with $\chi(W_a\otimes\Phi)\ge C_\epsilon^{-1}(a^2\chi(\Phi))^{2/5-\epsilon}$ for all $a\ge1$ and all $\Phi\ne0$.

## Description

The descent of [[S37385]] with an arbitrary state in place of the second $W$ factor. (a) is [[S35821]] for $\Phi\otimes W_c$ (project with $\frac12(I-\lambda Q)$, restrict two $X$-ones of $Q$ in $C$ to $0$). (b) is the slice count: $\langle1|_j\bigotimes_{i\ne j}\langle0|_i$ on $C$ maps $\psi_c$ to $\Phi$. (c): at each of $\lfloor a/4\rfloor$ stages $c\ge a/2$ take an optimal (so zero-sum free) decomposition, a term of $C$-projection $\ge aR/(2K)-1$ by (b), the cheap cluster of [[S37384]] (size $\approx\pi/D(K)$; the setting of [[S37382]] holds since $\psi_c$ vanishes where $|x_C|\ge2$), and the move (a); telescoping gives $23K^2D(K)\ge a^2R$.

A universal product law with exponents $(\frac45,\frac25)$; for $\Phi=W_m$ it is S37385's $m^{6/5}$, for $\Phi=W_m^{\otimes2}$ it gives the third layer [[S37781]]. It is weaker than MW$(\theta)$ ([[S33303]]) for every $\theta>0$ once $\chi(\Phi)\ge a^{4/3}$, and [[S37782]] shows the mechanism caps at $m^{4/3}$. NORM-BASED through [[S37382]], [[S37384]] (Lemma Q, [[S2303]](2)); vacuous at computable sizes.

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 1.1 (Theorem A).

## History

- 2026-11-23 created in round 57 by line 04 (third-layer adversary).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37700 (referee).
