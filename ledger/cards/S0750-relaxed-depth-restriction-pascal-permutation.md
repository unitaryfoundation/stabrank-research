---
id: S0750
aliases: [S0750]
kind: proposition
title: relaxed layer depth - monotone under restriction, Pascal lift costs only dimension, permutations and averaging do not lower it beyond enlargement
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0100, S0101, S0741]
related: [S0586, S0211, S0210, S0563, S0740, S0403]
proofs: [attacks/round29-depth/07-target-lever.md]
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [Dicke, exchange, relaxed, symmetry, slices]
statement_sha: 3115dee8af6229a2
---

## Statement

Write $e^{(K)}(D^n_k)$ for $e^{(K)}(\mathbf 1_{\Lambda_k})$ on $n$ qubits ([[S0741]]).
1. $e^{(K)}(D^{n-1}_k)\le e^{(K)}(D^n_k)$ and $e^{(K)}(D^{n-1}_{k-1})\le e^{(K)}(D^n_k)$, with no losslessness hypothesis.
2. $e^{(K+K')}(D^n_k)\le\max\big(e^{(K)}(D^{n-1}_k),e^{(K')}(D^{n-1}_{k-1})\big)$.
3. For a permutation $g$ of the coordinates and any stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$: $e^{\min}(gV,\mathbf 1_{\Lambda_k})=e^{\min}(V,\mathbf 1_{\Lambda_k})$ and $a_{\max}(gV)=a_{\max}(V)$. For a group $G$ of permutations, $\tilde V_G=\sum_{g\in G}gV$ has $\dim\le|G|\dim V$ and $e^{\min}(\tilde V_G,\mathbf 1_{\Lambda_k})\le e^{\min}(V,\mathbf 1_{\Lambda_k})$.
4. For $\sigma=\mathrm{SWAP}$ on two qubits and $s=\delta_{00}+\delta_{01}$, $s+\sigma s=2\delta_{00}+\delta_{01}+\delta_{10}$ is not a multiple of a stabilizer state. So the eigenspaces of a transposition on an invariant stabilizer span need not be stabilizer-spanned.

## Description

Route 07 of round 29, Props 2.2, 3.1, 3.2. (1) is restriction as in [[S0586]]; the relaxed problem does not need $\dim\rho V=\chi$. (2) is the Pascal lift $V_0\otimes|0\rangle+V_1\otimes|1\rangle$. In the relaxed problem the Pascal defect of [[S0211]] costs $\delta(n,k)$ dimensions and no depth, so strict subadditivity is irrelevant there (it matters only for [[S0210]]). (3): coordinate permutations preserve stabilizer states and $R^{2^n}$. The minimum over the $S_n$-orbit of rank-attaining spans is constant, and averaging over $G$ is a polynomial enlargement only when $|G|$ is polynomial, which [[S0740]] bounds. (4): Pauli splitting [[S0563]] does not extend to permutations. Also, the Reynolds projection of $S_n$ has a denominator of valuation $v(n!)=2(n-s_2(n))$, so the naive averaging bound loses up to about $2n$ in valuation. That this loss is actually incurred is not shown. Test: the sieve target's base span $\mathrm{span}(\mathbf 1_O,(-1)^{e_2}\mathbf 1_O)$ ([[S0403]]) is already $S_n$-invariant, of depth $2$.

## Evidence

`attacks/round29-depth/07-target-lever.md` §2 Proposition 2.2, §3 Propositions 3.1 and 3.2 (items (i) and (ii); item (iii) there is a Sketch citing round 15 and is not part of this card; as worded it is false at the edges, because states on the invariant flat $\{0,\mathbf 1\}$ put $\mathbf 1_{\Lambda_4}$ in the symmetric span at $n=8$; see `attacks/round29-depth/10-referee-07.md` §6).

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): Reynolds sentence reworded (upper bound on the loss only).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
