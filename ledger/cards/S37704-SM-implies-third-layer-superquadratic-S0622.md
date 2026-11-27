---
id: S37704
aliases: [S37704]
kind: theorem
title: SM (S37703) implies chi(W_m^(x3)) >= (m/2 - 1) m^(1+eps) and chi(D^n_3) >= n^(2+eps/2), hence S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0314]
assumes: [S37850]
concludes: [S0622]
related: [S37700, S37701, S37702, S33422, S33307, S0623]
proofs: [attacks/round57-layer-three/02-increment-law.md]
referees: [attacks/round57-layer-three/05-referee-02a.md, attacks/round57-layer-three/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Dicke, reduction, super-quadratic, third-layer]
lean:
statement_sha: 8ae3cf77938b554a
---

## Statement

If S37703 holds with constant $\epsilon$, then $\chi(W_m\otimes W_m\otimes W_m)\ge(\frac m2-1)\,m^{1+\epsilon}$ for all large $m$, and $\chi(D^n_3)\ge n^{2+\epsilon/2}$ for all large $n$. So S0622 holds with $k=3$.

## Description

Reduction card. Move lemma: if $M$ (composition of Pauli projections and single-qubit contractions) maps $\phi_c=W_m^{\otimes2}\otimes W_c$ to $\kappa\phi_{c-r}$, $\kappa\ne0$, then every decomposition $T$ of $\phi_c$ has $|T|\ge|\{t:Mt=0\}|+\chi(\phi_{c-r})$, since $M$ maps stabilizer states to stabilizer states or $0$. Descent from $c_0=m$: at each $c_i\ge\frac m2+1$ take the optimal decomposition and the move given by S37703, so $\chi(\phi_{c_i})\ge r_im^{1+\epsilon}+\chi(\phi_{c_{i+1}})$ with $c_{i+1}=c_i-r_i\ge\frac m2$; stop at the first $c_s<\frac m2+1$; then $\sum_ir_i=m-c_s>\frac m2-1$ and telescoping gives the first claim. Transfer: $\prod_{l=1}^3\frac12(I-Z^{B_l})$ over three blocks of size $m$ maps $D^{3m}_3$ to $W_m^{\otimes3}$ and stabilizer states to stabilizer states or $0$; with S0314 and $m=\lfloor n/3\rfloor$, $\chi(D^n_3)\ge(\frac{n}{6}-2)(\frac n3-1)^{1+\epsilon}\ge n^{2+\epsilon/2}$ for large $n$. With S0623 this reaches the goal S0023.

## Evidence

`attacks/round57-layer-three/02-increment-law.md`, Section 1.4 (move lemma, reduction).

## History

- 2026-11-23 created in round 57 by line 02 (increment law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/05-referee-02a.md, attacks/round57-layer-three/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): the sealed Statement names [[S37703]] (deprecated), while `assumes` points at [[S37850]]. The live reduction from that hypothesis is [[S37851]]; `assumes` left as found.
