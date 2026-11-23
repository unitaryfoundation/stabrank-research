---
id: S37701
aliases: [S37701]
kind: theorem
title: third layer at least n^(32/25 - o(1)) - chi(W_m^(x3)) >= m^(32/25) 2^(-O(sqrt log m)) and chi(D^n_3) >= n^(32/25) 2^(-O(sqrt log n)); at layer k the exponent 4/3 - (1/3)(2/5)^(k-1)
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S0314, S37385, S37700]
assumes: []
concludes: []
related: [S0622, S33281, S35358, S33284, S33303, S37702, S37703]
proofs: [attacks/round57-layer-three/02-increment-law.md]
referees: []
superseded_by: S37820
tags: [W-state, product, Dicke, lower-bound, polynomial, third-layer, NORM-BASED]
lean:
statement_sha: c55fc609acf96cf4
---

## Statement

$\chi(W_m\otimes W_m\otimes W_m)\ge m^{32/25}2^{-O(\sqrt{\log m})}$ and $\chi(D^n_3)\ge n^{32/25}2^{-O(\sqrt{\log n})}$. More generally, put $e_1=1$ and $e_k=\frac25(2+e_{k-1})$, i.e. $e_k=\frac43-\frac13(\frac25)^{k-1}$; then for each fixed $k\ge1$, $\chi(W_m^{\otimes k})\ge m^{e_k-o(1)}$ and $\chi(D^n_k)\ge n^{e_k-o(1)}$. Also $\chi(W_a\otimes D^b_2)\ge(a^2b^{6/5})^{2/5}2^{-O(\sqrt{\log(ab)})}$ for $a\ge8$.

## Description

S37700 with $\Psi=W_m\otimes W_m$ and $\chi(\Psi)\ge m^{6/5}2^{-O(\sqrt{\log m})}$ (S37385) gives $(m^{16/5})^{2/5}=m^{32/25}$; induction on $k$ with $\Psi=W_m^{\otimes(k-1)}$ gives $e_k$ ($e_2=\frac65$ is S37385, $e_3=\frac{32}{25}=1.28$, $e_4=\frac{164}{125}$, $e_5=\frac{828}{625}$, limit $\frac43$). Transfer: $\prod_{l=1}^k\frac12(I-Z^{B_l})$ over $k$ blocks of size $m$ maps $D^{km}_k$ to $W_m^{\otimes k}$ exactly (a weight-$k$ point with odd weight on each of $k$ blocks has weight one on each) and stabilizer states to stabilizer states or $0$; then S0314 for $n$ not divisible by $k$. **Raises the third-layer exponent from $\frac65$ (restriction, S0314 with S37385) to $\frac{32}{25}$.** It does not approach S0622: the descent of S37700 is capped at $n^{4/3+o(1)}$ at every layer, and even a polylogarithmic UC threshold would give only $n^{7/4}$ at layer 3 (recursion $e_k=\frac{2+e_{k-1}}{2+\lambda}$, ceiling $\frac2{1+\lambda}$). Reaching $2+\epsilon$ by moves needs a move killing $m^{1+\epsilon}$ terms per coordinate (S37703, S37704). NORM-BASED through S37700. Vacuous at computable sizes.

## Evidence

`attacks/round57-layer-three/02-increment-law.md`, Section 1.2 (cut, Corollaries D1-D3, ceiling).

## History

- 2026-11-23 created in round 57 by line 02 (increment law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37820 (referee).
