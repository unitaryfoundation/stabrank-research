---
id: S40687
aliases: [S40687]
kind: theorem
title: unconditional single-halving drop m^(4/15-o(1)) via support collapse, plus multi-move epoch ceiling and Z_S primal-dual barrier (NORM-BASED)
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0314, S35821, S36780, S37384, S37700, S37880, S40685, S40686]
assumes: []
concludes: []
related: [S37385, S37745, S40407, S40408, S40410, S40690]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: []
superseded_by: S40801
tags: [W-state, product, local-uncertainty, restriction, barrier, second-layer, NORM-BASED, round62]
lean:
statement_sha: 32b644ee3d0fd69a
---

## Statement

- (a) (Unconditional single-halving heavy cluster.) There exist absolute constants $C_0,C>0$ such that for every integer $a\ge 8$, every nonzero $\Phi$ with $g=\chi(\Phi)\ge\sqrt a$, and every optimal decomposition $T$ of $W_a\otimes\Phi$ with $K=|T|\le(a^2 g^{2/3})^{6/13}2^{-C_0\sqrt{\log_2(2ag)}}$: either some block-$A$ Hermitian Pauli fixes at least $\frac{a g^{2/3}}{K^{7/6}}2^{-C\sqrt{\log_2(2ag)}}$ terms of $T$, or some $S\subseteq A$ of size $\lfloor a/2\rfloor$ yields a zero-sum-free restricted decomposition $T''$ of $W_{A\setminus S}\otimes\Phi$ ($|T''|\le K$) in which some block-$(A\setminus S)$ Hermitian Pauli fixes at least $\frac{a g^{2/3}}{K^{7/6}}2^{-C\sqrt{\log_2(2ag)}}$ terms of $T''$. Consequently, whenever $K\le(a^2 g^{2/3})^{6/13}2^{-C_0\sqrt{\log_2(2ag)}}$,
  $$\chi(W_a\otimes\Phi)-\chi\big(W_{\lceil a/2\rceil-2}\otimes\Phi\big)\ \ge\ \frac{a g^{2/3}}{K^{7/6}}\,2^{-C\sqrt{\log_2(2ag)}}$$
  (at layer $2$ and $K=m^{6/5}$, an unconditional single-halving drop of $m^{4/15-o(1)}\gg m^{1/5}$ with zero junk-excess assumption).
- (b) (Multi-move epoch ceiling and $Z_S$ primal-dual barrier.)
  1. Running $t$ consecutive R5 moves on a single $s$-restricted decomposition $T'$ of $W_{a-s}\otimes\Phi$ ($S_C\le\frac{a-s}{s+1}S_{\mathrm{dim}}$) satisfies $\dim\pi_{B'_x}(V_w^{(t)})\le|B'_x\cap C(V_{w_0}^{(0)})|+t$, capping $t\le\lfloor p_0/8\rfloor$ ($p_0\asymp ag/K$); optimizing the per-coordinate gain $\gamma_2(s)\asymp\frac{(ag)^2\sqrt s}{K^2(s+ag/K)\sqrt{S_{\mathrm{dim}}}}$ at $s\asymp ag/K$ balances Move 1's $\gamma_1\asymp S_{\mathrm{dim}}/K^{3/2}$ at the exact [[S37700]] rate $ag/K^{3/2}$ ($m^{6/5}$ at layer 2).
  2. Avoiding restriction via slice-wise closure in the reduced Lagrangian pseudometric $\bar\delta_S(x,w)=D'-\dim(\bar L_x^{(S)}\cap\bar L_w^{(S)})$ ($\bar L_w^{(S)}=\{P_{D'}:\exists z\in\mathbb F_2^S,(Z_S^z,P_{D'})\in L_w\}$) fails to lift to a common global Pauli on $T$: the family $w_j=\sum_{b,y}(-1)^{b\cdot M_j y}|b\rangle_S|y\rangle_{D'}$ has $\bar\delta_S(w_i,w_j)=0$ for all $i,j$, yet $(Z_S^z\otimes X_{D'}^v)w_j=\pm w_j$ forces term-dependent $z=M_j v$ (the exact Fourier dual on $S$ of dense support junk).

## Description

Combines the Support-Collapse Lemma [[S40686]] with Coordinate-Support Local Closure [[S40685]] to unconditionally force a single-halving cluster of size $m^{4/15-o(1)}$ (strictly exceeding [[S37385]]'s $m^{1/5}$ cluster size) without any `BJ` or sparsity hypothesis, and simultaneously proves the two sharp barriers explaining why neither multi-move epochs on a single $s$-restriction nor slice-wise $\bar\delta_S$-closure immediately telescopes this cluster over $\Omega(m)$ stages to beat $m^{6/5}$. NORM-BASED through [[S40685]] / [[S37384]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.3 (Theorem 1.8).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
