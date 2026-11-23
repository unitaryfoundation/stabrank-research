---
id: S37741
aliases: [S37741]
kind: theorem
title: third layer above six fifths - chi(W_m^(x)3) and chi(D^n_3) are at least n^(32/25 - o(1)); at layer k the exponent is 4/3 - (1/3)(2/5)^(k-1) (NORM-BASED)
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S37385, S37740]
assumes: []
concludes: []
related: [S0622, S37742, S35691]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md]
referees: []
superseded_by: S37820
tags: [Dicke, third-layer, W-state, product, NORM-BASED]
lean:
statement_sha: 4d97dd2a759e2395
---

## Statement

Let $\beta_1=1$ and $\beta_k=\frac25(2+\beta_{k-1})$, i.e. $\beta_k=\frac43-\frac13(\frac25)^{k-1}$. For every fixed $k\ge1$ there are constants $C_k,C'_k$ with $\chi(W_m^{\otimes k})\ge m^{\beta_k}2^{-C_k\sqrt{\log m}}$ for $m\ge2$ and $\chi(D^n_k)\ge n^{\beta_k}2^{-C'_k\sqrt{\log n}}$ for $n\ge2k$. In particular $\chi(W_m\otimes W_m\otimes W_m)\ge m^{32/25-o(1)}$ and $\chi(D^n_3)\ge n^{32/25-o(1)}$.

## Description

Induction on $k$ with [[S37740]] at $a=m$, $\Phi=W_m^{\otimes(k-1)}$: $K^{5/2}2^{O(\sqrt{\log m})}\ge m^{2+\beta_{k-1}}$. Transfer: the commuting projectors $\frac12(I-Z_{A_j})$ on $k$ blocks of size $m$ map $D^{km}_k$ onto $W_m^{\otimes k}$ and stabilizer states to stabilizer states or $0$; $\chi(D^n_k)$ is nondecreasing in $n$. $k=2$ is S37385 ($\frac65$). **At $k=3$ the third-layer exponent rises from $\frac65$ (restriction) to $\frac{32}{25}$.** The recursion's limit is $\frac43$, so no fixed layer reaches $2$ this way; with a hypothetical threshold $N^{\lambda}$ in Lemma Q the limit would be $\frac2{1+\lambda}\le2$ (S37742). As a product law it is MW$(\frac2{25})$ at balanced shapes only (S33303 needs $\theta>\frac45$).

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.1 (Corollary B1 and checks).

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37820 (referee).
