---
id: S37851
aliases: [S37851]
kind: theorem
title: SM' (S37850) implies chi(W_m^(x3)) >= (m/2 - 2) m^(1+eps) and chi(D^n_3) >= n^(2+eps/2), hence S0622 at k = 3 (corrects the hypothesis of S37704)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0314]
assumes: [S37850]
concludes: [S0622]
related: [S37704, S37703, S37852, S37701, S0623, S35511]
proofs: [attacks/round57-layer-three/06-referee-02b.md]
referees: []
superseded_by:
tags: [W-state, product, Dicke, reduction, super-quadratic, third-layer]
lean:
statement_sha: 140ca3f553e38858
---

## Statement

If S37850 holds with constant $\epsilon$, then $\chi(W_m\otimes W_m\otimes W_m)\ge(\frac m2-2)\,m^{1+\epsilon}$ for all large $m$, and $\chi(D^n_3)\ge n^{2+\epsilon/2}$ for all large $n$. So S0622 holds with $k=3$.

## Description

Reduction card; the proof of S37704 with the range of S37850. Write $\phi_c=W_m\otimes W_m\otimes W_c$ and $K_c=\chi(\phi_c)$. Move lemma: if $M$ (Pauli projections and $r$ single-qubit contractions, followed by a qubit relabelling) maps $\phi_c$ to $\kappa\phi_{c-r}$ with $\kappa\ne0$, then every decomposition $T$ of $\phi_c$ has $|T|\ge|\{t:Mt=0\}|+K_{c-r}$, because $M$ sends stabilizer states to multiples of stabilizer states or $0$ and the nonzero images span a space containing $\phi_{c-r}$. Descent: $c_0=m$; while $c_i\ge\frac m2+2$, S37850 gives an optimal $T_i$, a move with $1\le r_i\le c_i-\frac m2$ and $K_{c_i}\ge r_im^{1+\epsilon}+K_{c_{i+1}}$, $c_{i+1}=c_i-r_i\ge\frac m2$. It stops at the first $c_s<\frac m2+2$, so $\sum_ir_i=m-c_s>\frac m2-2$ and $K_m\ge(\frac m2-2)m^{1+\epsilon}$. Transfer: $\prod_{l=1}^3\frac12(I-Z^{B_l})$ over three blocks of size $m$ maps $D^{3m}_3$ to $W_m^{\otimes3}$ and stabilizer states to stabilizer states or $0$; with S0314 and $m=\lfloor n/3\rfloor\ge\frac n3-1$, $\chi(D^n_3)\ge(\frac n6-\frac52)(\frac n3-1)^{1+\epsilon}\ge n^{2+\epsilon/2}$ for large $n$. With S0623 this reaches S0023.

Since S37703 implies S37850, this card implies S37704; it replaces S37704 as the live link, because S37703 fails if product decompositions are optimal (S37852(c)) while S37850 holds in that scenario for every $\epsilon<\frac15$. Consistency: S37850 also forces $\gamma(m,m)\ge m^{1+\epsilon}$ (S37852(b)), the product analogue of the Pascal cap S35511.

## Evidence

`attacks/round57-layer-three/06-referee-02b.md`, Section 1.5; move lemma and original reduction in `attacks/round57-layer-three/02-increment-law.md`, Section 1.4.

## History

- 2026-11-23 created in round 57 by referee 06 (referee B of line 02) as the corrected form of S37704.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
