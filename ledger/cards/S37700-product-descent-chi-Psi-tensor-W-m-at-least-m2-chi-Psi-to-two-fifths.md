---
id: S37700
aliases: [S37700]
kind: theorem
title: product descent - chi(Psi tensor W_m) >= (m^2 chi(Psi))^(2/5) 2^(-O(sqrt log(m chi(Psi)))) for every nonzero vector Psi; a weak increment law in the W block
status: refereed
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S37382, S37384, S36660, S36820]
assumes: []
concludes: []
related: [S37385, S35821, S36372, S33303, S33421, S33292, S37701, S37702, S37703]
proofs: [attacks/round57-layer-three/02-increment-law.md]
referees: [attacks/round57-layer-three/05-referee-02a.md, attacks/round57-layer-three/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Dicke, lower-bound, polynomial, descent, increment-law, NORM-BASED, third-layer]
lean:
statement_sha: e798186024003aa9
---

## Statement

Let $\Psi\ne0$ be a vector on a finite set $R$ of qubits, $m\ge8$, and $W_m$ the W state on a disjoint block $C$ of $m$ qubits. Let $K=\chi(\Psi\otimes W_m)$, $g=\chi(\Psi)$, $\Lambda$ the function of S36660, $H^*_k=\lfloor\Lambda(K)+\log_2k\rfloor+1$, $\pi=\frac{mg}{2K}-1$, and $k\ge0$ the largest integer with $2kH^*_k(2+\ln k)+k+1\le\pi$ ($k=0$ if there is none). Then $K\ge\lfloor m/4\rfloor(k+1)$. Consequently
$$\chi(\Psi\otimes W_m)\ \ge\ \big(m^2\chi(\Psi)\big)^{2/5}\,2^{-O(\sqrt{\log(m\chi(\Psi))})},$$
with an absolute constant in $O(\cdot)$.

## Description

Round 56's descent (Theorem E, S37385) with an arbitrary vector $\Psi$ in place of the second $W$ factor. Facts for $\phi_c=\Psi\otimes W_c$: $\chi(\phi_{c-1})\le\chi(\phi_c)$ ($\langle0|$ on a $C$-qubit); $\phi_c=0$ where $|x_C|\ge2$; *slice service*: contracting $C$ with $e_j$ gives $\Psi$, so every decomposition has $\sum_u(\dim\pi_C(V_u)+1)\ge c\,g$ (a flat of dimension $p$ contains at most $p+1$ unit vectors); *R5 move*: a Hermitian Pauli $Q$ with two $X$-ones in $C$ gives $|T|\ge|T_{Q,\lambda}|+\chi(\phi_{c-2})$ (proof of S35821 verbatim). Descent over $c=m,m-2,\dots>m/2$ with a fresh optimal (hence zero-sum free) decomposition at each stage: slice service gives a term with $\pi^C\ge mg/(2K)-1$, the cheap-cluster theorem S37384 (which only needs $\phi=0$ on $Y_C$) gives a block Pauli fixing $k+1$ terms, R5 removes them with two coordinates. Asymptotics: $k+1\gtrsim mg/(K\Lambda(K))$ up to logarithms, so $K^2\Lambda(K)\gtrsim m^2g$ and $\Lambda(K)=K^{1/2+o(1)}$ (S36820). At $\Psi=W_m$ it is exactly S37385 ($m^{6/5}$). It is an increment law in the $W$ block with increment $\approx c\chi(\Psi)/(K\Lambda(K))$ per two coordinates, against $\epsilon\chi(\Psi)$ for the product form of IIL3 (S33421). NORM-BASED through Lemma Q (S36820, S2303(2)). Vacuous at computable sizes. Ceiling: the gain per stage is at most $c/(4\Lambda(K))+1$, so the method never proves more than $c^{4/3+o(1)}$; with a UC threshold $N^{\lambda}$ the exponent relation is $K^{2+\lambda}\gtrsim m^2g$.

## Evidence

`attacks/round57-layer-three/02-increment-law.md`, Section 1.1 (Lemma D0, Theorem D) and 1.5 (checks).

## History

- 2026-11-23 created in round 57 by line 02 (increment law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/05-referee-02a.md, attacks/round57-layer-three/06-referee-02b.md (fixes listed there).
