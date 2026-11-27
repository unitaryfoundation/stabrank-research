---
id: S40801
aliases: [S40801]
kind: theorem
title: unconditional single-halving drop m^(4/15-o(1)) via support collapse, plus multi-move epoch ceiling and Z_S primal-dual barrier (corrects S40687) (NORM-BASED)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0314, S35821, S36780, S37384, S37700, S37880, S40686, S40800]
assumes: []
concludes: []
related: [S37385, S37745, S40407, S40410, S40600, S40687, S40803]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md, attacks/round62-dicke-beyond-32-25/11-referee-08.md]
referees: []
superseded_by:
tags: [W-state, product, local-uncertainty, restriction, barrier, second-layer, NORM-BASED, round62]
lean:
statement_sha: 5a38ea2b226edd4e
---

## Statement

- (a) (Unconditional single-halving heavy cluster.) There exist absolute constants $C_0,C>0$ such that for every integer $a\ge 8$, every nonzero $\Phi$ on a disjoint qubit set $R$ with $g=\chi(\Phi)\ge\sqrt a$, and every optimal decomposition $T$ of $W_a\otimes\Phi$ (with block $A$ of size $a$) having $K=|T|\le(a^2 g^{2/3})^{6/13}2^{-C_0\sqrt{\log_2(2ag)}}$: either some Hermitian Pauli operator on $A\cup R$ whose $X$-part has at least two ones in $A$ fixes at least $\frac{a g^{2/3}}{K^{7/6}}2^{-C\sqrt{\log_2(2ag)}}$ terms of $T$, or some $S\subseteq A$ of size $\lfloor a/2\rfloor$ yields a zero-sum-free restricted decomposition $T''$ of $W_{A\setminus S}\otimes\Phi$ ($|T''|\le K$) in which some Hermitian Pauli operator on $(A\setminus S)\cup R$ whose $X$-part has at least two ones in $A\setminus S$ fixes at least $\frac{a g^{2/3}}{K^{7/6}}2^{-C\sqrt{\log_2(2ag)}}$ terms of $T''$. Consequently, whenever $K\le(a^2 g^{2/3})^{6/13}2^{-C_0\sqrt{\log_2(2ag)}}$,
  $$\chi(W_a\otimes\Phi)-\chi\big(W_{\lceil a/2\rceil-2}\otimes\Phi\big)\ \ge\ \frac{a g^{2/3}}{K^{7/6}}\,2^{-C\sqrt{\log_2(2ag)}}$$
  (at layer $2$ and $K=m^{6/5}$, an unconditional single-halving drop of $m^{4/15-o(1)}\gg m^{1/5}$ from a single Pauli with zero junk-excess assumption).
- (b) (Multi-move epoch ceiling and $Z_S$ primal-dual barrier.)
  1. Running $t$ consecutive R5 moves on a single $s$-restricted decomposition $T'$ of $W_{a-s}\otimes\Phi$ ($S_C\le\frac{a-s}{s+1}S_{\mathrm{dim}}$) satisfies $\dim\pi_{B'_x}(V_w^{(t)})\le|B'_x\cap C(V_{w_0}^{(0)})|+t$, capping $t\le\lfloor p_0/8\rfloor$ ($p_0\asymp ag/K$); optimizing the per-coordinate gain $\gamma_2(s)\asymp\frac{(ag)^2\sqrt s}{K^2(s+ag/K)\sqrt{S_{\mathrm{dim}}}}$ at $s\asymp ag/K$ balances Move 1's $\gamma_1\asymp S_{\mathrm{dim}}/K^{3/2}$ at the exact [[S37700]] rate $ag/K^{3/2}$ ($m^{6/5}$ at layer 2).
  2. Avoiding restriction via slice-wise closure in the reduced Lagrangian pseudometric $\bar\delta_S(x,w)=D'-\dim(\bar L_x^{(S)}\cap\bar L_w^{(S)})$ ($\bar L_w^{(S)}=\{P_{D'}:\exists z\in\mathbb F_2^S,(Z_S^z,P_{D'})\in L_w\}$) fails to lift to a common global Pauli on $T$: the family $w_j=\sum_{b,y}(-1)^{b\cdot M_j y}|b\rangle_S|y\rangle_{D'}$ has $\bar\delta_S(w_i,w_j)=0$ for all $i,j$, yet $(Z_S^z\otimes X_{D'}^v)w_j=\pm w_j$ forces term-dependent $z=M_j v$ (the exact Fourier dual on $S$ of dense support junk).

## Description

Corrected replacement for [[S40687]]. Replaces "block-$A$ Hermitian Pauli" / "block-$(A\setminus S)$ Hermitian Pauli" in Statement (a) with the exact condition from [[S37880]] and [[S35821]] ("Hermitian Pauli operator on $A\cup R$ [resp. $(A\setminus S)\cup R$] whose $X$-part has at least two ones in $A$ [resp. $A\setminus S$]") and points `uses` to [[S40800]]. All mathematical arguments — including the exact entangled restriction identity $V_{w'}^{A'}=\pi_{A'}(V_{w,S}^A)$, zero-sum-free pruning, Move 1 vs Move 2 balancing, the $t$-move support-inflation bound, and the bipartite graph-state counterexample for $\bar\delta_S$ — are independently verified in `11-referee-08.md`. NORM-BASED through [[S40800]] / [[S37384]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.3 (Theorem 1.8).
- `attacks/round62-dicke-beyond-32-25/11-referee-08.md`, Section 2.4.

## History

- 2026-11-25 created in round 62 by referee 11 as corrected replacement for S40687.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
