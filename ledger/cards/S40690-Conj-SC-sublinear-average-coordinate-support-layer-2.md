---
id: S40690
aliases: [S40690]
kind: conjecture
title: Conj SC(eta) - sublinear average block-A coordinate support at layer 2 - some optimal decomposition of W_a (x) W_m has mean |C(pi_A(V_w))| <= a^(1 - eta)
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S0319, S37385, S37820, S37940, S37883, S38090, S40410, S40685, S40688, S40691]
proofs: []
referees: []
superseded_by: S40803
tags: [W-state, second-layer, coordinate-support, structure, open, round62]
lean:
statement_sha: 4c933659b071f841
---

## Statement

For a real $\eta\in(0,1]$, $\mathrm{SC}(\eta)$ is the assertion: there exists $m_0$ such that for all integers $m\ge m_0$ and $a\in[\lceil m/2\rceil,m]$, some optimal decomposition $T$ of $W_a\otimes W_m$ (with block $A$ of size $a$) satisfies
$$\frac{1}{|T|}\sum_{w\in T}\big|C\big(\pi_A(V_w)\big)\big|\ \le\ a^{1-\eta},$$
where $C(V):=\{i\in A:\exists v\in V\text{ with }v_i=1\}$ is the coordinate support of $V\le\mathbb F_2^A$.

## Description

Calibrated replacement for [[S40410]] (`Conj BJ(delta)`) isolating the exact coordinate-support sparsity property needed for [[S40685]](b) to push unconditional lower bounds on $\chi(D^n_2)$ strictly past $n^{6/5}$ (up to $n^{7/5-o(1)}$ as $\eta\to 1$, with no $16/13$ cap) and $\chi(D^n_3)$ strictly past $n^{32/25}$ ([[S40691]]).

Restatement check:
1. *Calibrated against every known construction (fixing [[S40410]]'s conflict with [[S0319]]):* Pair products ($|C|=2$), spread decompositions ([[S37940]], $|C|=2$), box decompositions ([[S37883]], $|C|=2$), padded $O_k$ identities ([[S38090]]), AND the sharpest known layer-2 family [[S0319]] ($\frac{1}{K_j}\sum|C|<4$ for all $j\ge 1$ by [[S40688]](b)) all satisfy $\mathrm{SC}(\eta)$ for every $\eta<1$.
2. *Non-vacuous under lower bounds on $\gamma(m,m)$:* Even if $\gamma(m,m)=\Theta(m^2)$, $\mathrm{SC}(\eta)$ asserts a structural sparsity property of optimal decompositions not implied by any rank lower bound.
3. *Stronger consequence than [[S40410]]:* By [[S40691]], $\mathrm{SC}(\eta)$ yields $\gamma(m,m)\ge m^{\frac{6+\eta}{5}-o(1)}$ (up to $m^{7/5-o(1)}$) without the $16/13$ cap of [[S40411]], and $\chi(D^n_3)\ge n^{\frac{32+2\eta}{25}-o(1)}$.
4. *Consistent with all barriers:* Existential ("some optimal decomposition"), stays below $n^{3/2}$, and does not ask for universal sharing.

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Sections 1.3 and 2.1.

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
