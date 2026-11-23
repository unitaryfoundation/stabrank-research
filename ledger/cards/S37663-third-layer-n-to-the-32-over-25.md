---
id: S37663
aliases: [S37663]
kind: theorem
title: third layer at least n^(32/25 - o(1)); layer k at least n^(beta_k - o(1)) with beta_k = 4/3 - (1/3)(2/5)^(k-1)
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37700, S37385, S33285, S0030, S0004]
assumes: []
concludes: []
related: [S0622, S33284, S37660, S37664]
proofs: [attacks/round57-layer-three/01-product-law.md]
referees: []
superseded_by: S37820
tags: [Dicke, third-layer, W-state, product, lower-bound, polynomial, NORM-BASED]
lean:
statement_sha: e5210680e3cf84dd
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$, $\gamma_k(m)=\chi(W_m^{\otimes k})$ and $\beta_k=\frac43-\frac13(\frac25)^{k-1}$ ($\beta_1=1$, $\beta_2=\frac65$, $\beta_3=\frac{32}{25}$, $\beta_4=\frac{164}{125}$). Then:
(a) $\chi(W_a\otimes W_b\otimes W_c)\ge(a^2\gamma(b,c))^{2/5}2^{-O(\sqrt{\log(2abc)})}$, and $\gamma_3(m)\ge m^{32/25}2^{-O(\sqrt{\log m})}$;
(b) $\chi(D^n_3)\ge n^{32/25}2^{-O(\sqrt{\log n})}$;
(c) for every fixed $k\ge1$, $\gamma_k(m)\ge m^{\beta_k}2^{-O_k(\sqrt{\log m})}$ and $\chi(D^n_k)\ge n^{\beta_k}2^{-O_k(\sqrt{\log n})}$ for $n\ge k$.

## Description

Raises the third-layer exponent from $\frac65$ (restriction to the second layer, [[S37385]]) to $\frac{32}{25}=1.28$. (a) is [[S37662]] at $\Phi=W_b\otimes W_c$ with S37385; (b) is S37662 at $\Phi=D^{\lceil n/2\rceil}_2$ after the split $2\chi(D^n_3)\ge\chi(W_{\lfloor n/2\rfloor}\otimes D^{\lceil n/2\rceil}_2)$ ([[S33285]](1)), since $\frac25(2+\frac65)=\frac{32}{25}$; (c) is induction with $\beta_k=\frac25(2+\beta_{k-1})$ and the transfer $\chi(D^{km}_k)\ge\gamma_k(m)$ (the commuting projectors $\frac12(I-Z^{A_j})$ on $k$ blocks of $m$ qubits map the layer-$k$ indicator to $\bigotimes_jW_{A_j}$), plus monotonicity of $\chi(D^n_k)$ in $n$. The exponents increase to $\frac43$, never to $2$: this route cannot reach [[S0622]] ([[S37664]]). NORM-BASED through S37382 and S2303(2); vacuous at computable sizes.

## Evidence

`attacks/round57-layer-three/01-product-law.md`, Section 1.3 (Corollary L).

## History

- 2026-11-23 created in round 57 by line 01 (product law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37820 (referee).
