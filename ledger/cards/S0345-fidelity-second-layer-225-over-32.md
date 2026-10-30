---
id: S0345
aliases: [S0345]
kind: theorem
title: F(D^n_2) = 225/(32 C(n,2)) for n >= 6; F(D^n_k) >= C(n,k)/2^(n-1); r ||a||^2 >= 32 C(n,2)/225
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0063, S0032, S0348]
proofs: [writeup/series/08e_free_weights_norms.tex, attacks/dicke-program/proofs/free_weights_and_filtration.tex, attacks/dicke-program/proofs/layer_fidelity.py]
referees: [attacks/round35-repair/referee-R01.md]
superseded_by:
tags: [Dicke, fidelity]
statement_sha: a9902171101909d0
---

## Statement

For nonempty $\Lambda\subseteq\mathbb F_2^n$ and $t=\mathbf 1_\Lambda/\sqrt{|\Lambda|}$, the stabilizer fidelity is $F(t)=|\Lambda|^{-1}\max_A2^{-\dim A}|A\cap\Lambda|^2$ over all flats $A$, attained by the constant-phase state on a maximizing flat. In particular $F(D^n_2)=225/(32\binom n2)$ for $n\ge6$ (attained by the even-weight indicator of six of the qubits), $F(D^5_2)=5/8$, $F(D^4_2)=3/4$, and $F(D^n_k)\ge\binom nk/2^{n-1}$ (the parity class of $k$). Hence every decomposition $D^n_2=\sum_{j\le r}a_j\hat s_j$ into unit stabilizer states has $r\|a\|_2^2\ge32\binom n2/225$ for $n\ge6$.

## Description

Note 8e, Theorem 4. By exact enumeration of all flats the parity-class value is the fidelity at $(5,2)$, $(6,3)$, $(7,3)$, $(8,3)$, $(8,4)$ ($5/8$, $5/8$, $35/64$, $7/16$, $35/64$), and the enumeration reproduces $F(W_n)=9/(4n)$ ([[S0032]]) and $F(W_a\otimes W_b)=81/(16ab)$ (Note 6c) for $n\le8$. The $k=2$ analogue of Farrokh's [[S0063]] ($\rho_3=225/8$ at $k=3$); the general order $\Theta_k(n^{-k})$ is [[S0348]]. The coefficient-norm table of the note (data) lists $\|a\|_2^2$ of the known minimal decompositions.

## Evidence

`writeup/series/08e_free_weights_norms.tex` (Theorem 4, coefficient-norm table); scripts `attacks/dicke-program/proofs/layer_fidelity.py`, `attacks/dicke-program/proofs/coefficient_norms.py`, data `attacks/dicke-program/proofs/layer_fidelity.json`, `attacks/dicke-program/proofs/coefficient_norms.json`.

## History

- 2026-10-02 card created from Note 8e of the Dicke series.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R01.md`): Minor. All clauses hold. Repairs: edge bound $\mu(d)$ and Note 7 Prop 3 absent from `uses`; proof omits the whole-cube flat at $n=4,5$. |
