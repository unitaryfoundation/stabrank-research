---
id: S40925
aliases: [S40925]
kind: proposition
title: continuous-norm barrier, small-dim orthogonality and R^3 code-merging obstruction for mod-r point-rank, and non-implication of S40689 for SC
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0040, S2300, S40689, S40800]
assumes: []
concludes: []
related: [S40803, S40920, S40926, S40927]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md]
referees: []
superseded_by: S41081
tags: [barrier, point-rank, approximate-rank, code-merging, support-dimension, round62]
lean:
statement_sha: 9229a9dea15c0dba
---

## Statement

- (a) (Continuous-norm / approximate-rank barrier.) For every pair of integers $w\ge 1, r\ge 1$ and every $\varepsilon>0$, the state $\Psi_\varepsilon:=|0^{4r+2}\rangle+\varepsilon W_{4r+2}$ on $4r+2$ qubits satisfies $\chi(\Psi_\varepsilon)\ge 2r$, yet
  $$\mathrm{dist}_2\Big(\delta_{0^w}\otimes\Psi_\varepsilon,\ \mathrm{span}\big\{\delta_{0^w}\otimes|0^{4r+2}\rangle\big\}\Big)\ =\ \varepsilon\sqrt{4r+2}\ \xrightarrow{\varepsilon\to 0}\ 0,$$
  approximated arbitrarily closely using $1\le r$ middle term and $|S_F|=0$ fat terms. Consequently, no proof mechanism whose contradiction depends solely on deriving $\chi_{\varepsilon'}(\Psi)\le r$ at some $\varepsilon'>0$ (without target-specific approximate-rank lower bounds on $\Psi$) can prove any nontrivial lower bound on $|S_F|$ from the exact-rank hypothesis $\chi(\Psi)\ge 2r$.
- (b) (Small-dim/fat-cluster orthogonality and $\mathbb R^3$ code-merging cancellation obstruction.) Let $\mathcal C_a\subseteq\mathbb C^{\mathbb F_2^w}\otimes\mathbb C^{\mathbb F_2^{n_R}}$ be any stabilizer code with orthogonal projector $P_{\mathcal C_a}$ and $\dim X_F(H_{\mathcal C_a})\ge d_{\mathrm{eff}}$, and let $S_{\mathrm{small}}$ be any family of $r$ stabilizer states on $F\cup R$ each satisfying $\dim\pi_F(\mathrm{supp}\,s)\le B$. Setting $\mathcal S_{\mathrm{small}}:=\mathrm{span}(S_{\mathrm{small}})$,
  $$\big\|\Pi_{\mathcal S_{\mathrm{small}}}\,P_{\mathcal C_a}\big\|_{\mathrm{op}}\ \le\ \sqrt r\,2^{\frac{B-d_{\mathrm{eff}}}{2}}.$$
  Nevertheless, bounding $\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal A_{\mathrm{fat}}}\|_{\mathrm{op}}\le\epsilon$ and $\|P_{\mathcal A_{\mathrm{mid}}}P_{\mathcal A_{\mathrm{fat}}}\|_{\mathrm{op}}\le\frac15$ (in a [[S2300]] code-merging decomposition $|0^w\rangle\otimes|\Phi\rangle=|w_{\mathrm{small}}\rangle+\sum_{b\in\mathcal A_{\mathrm{mid}}}|v_b\rangle+\sum_{a\in\mathcal A_{\mathrm{fat}}}|v_a\rangle$ that sets aside $T_{\mathrm{small}}$) does NOT bound $\|v_{\mathrm{fat}}\|_2$ in terms of $\|\Phi\|_2$: for every $\theta\in(0,\frac\pi 2)$ with $\sin\theta\le\frac15$, the unit vectors $u_1=(1,0,0),u_2=(\cos\theta,0,-\sin\theta),u_3=(0,0,1)\in\mathbb R^3$ satisfy $\langle u_1|u_3\rangle=0$, $|\langle u_2|u_3\rangle|=\sin\theta\le\frac15$, and $\cot\theta\,u_1-\csc\theta\,u_2-u_3=0$.
- (c) (Non-implication of [[S40689]] for average coordinate support.) For any $K\ge m$ and $D^*\ge ag/K-2$, the consecutive-gap law of [[S40689]] is satisfied by a dimension profile having only $\lceil D^*/\sqrt{32K\log_2(2a)}\rceil$ terms below $D^*$ while all remaining terms have $\dim P_t=a-1$; moreover, even $1$-dimensional subspaces of $\mathbb F_2^a$ can have coordinate support $|C(V)|\ge a-1$. Thus [[S40689]] alone does not bound average coordinate support in [[S40800]] / [[S40803]].

## Description

Precise map of the obstructions blocking naive extensions of [[S2300]]/[[S4394]](A) and [[S40689]] above exponent $4/3$ ([[S40920]](b)):
- (a) Shows why any proof of `MVPR(\alpha)` ([[S40926]]) from the exact hypothesis $\chi(\Psi)\ge 2r+1$ must be scale-invariant / algebraic or support-exact (like [[S40920]](a)–(c) and [[S40921]]), rather than purely $\ell_2$-approximative.
- (b) Proves the sharp small-dim/fat-cluster orthogonality bound (via uniform $\ell_2$-mass distribution of every vector in $\mathcal C_a$ across cosets of $X_F(H_{\mathcal C_a})$) and pins down why [[S2300]] code merging hits an obstruction when $S_{\mathrm{mid}}$ forms a dense dimension ladder from $0$ to $d$ with no empty gap of width $\Omega(\sqrt{K\log K})$: setting aside low-dim clusters $T_{\mathrm{small}}$ permits unbounded cancellation with $T_{\mathrm{large}}\cap S_{\mathrm{mid}}$, whereas merging them into $T_{\mathrm{large}}$ can inflate cluster size to $r\gg\sqrt{K/\log K}$.
- (c) Rules out deriving `SC(\eta)` ([[S40803]]) from the empty-shell dimension-gap theorem [[S40689]] alone.

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.4 (Proposition 1.6).

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
