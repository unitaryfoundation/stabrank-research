---
id: S0301
aliases: [S0301]
kind: definition
title: layer constant c*_k, c* at k = 2, W product gamma(a,b), c**
status: stated
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0036]
proofs: []
referees: []
superseded_by:
tags: [definition, Dicke, W-state, layer-constant]
lean: defined: Dicke.Sym.Gamma.gamma
statement_sha: 6ef2e5c17fb2099c
---

## Statement

For fixed $k\ge1$, $c^*_k=\inf_{s\ge k}\chi(D^s_k)/\binom sk$; at $k=2$ the second-layer constant is normalized by $n^2$, $c^*=c^*_2/2$. For a $k$-uniform hypergraph $H$, $\chi(H)$ is the stabilizer rank of the indicator of its edge set, a vector on $|V(H)|$ qubits supported in the weight-$k$ layer. For $a,b\ge1$, $\psi_{a,b}=\delta_{a,1}\otimes\delta_{b,1}=\sum_{i\le a,\,j\le b}|e_i+f_j\rangle$ (the edge indicator of $K_{a,b}$, two copies of the $W$ state), $\gamma(a,b)=\chi(W_a\otimes W_b)=\chi(\psi_{a,b})$, and $c^{**}=\inf_{a,b\ge1}\gamma(a,b)/(ab)$.

## Description

Conventions of Notes 6, 6b, and 6d of the Dicke series. [[S0309]] shows that the infimum defining $c^*_k$ is also the limit $\lim_n\chi(D^n_k)/\binom nk$ and the infimum of $\chi(H)/|E(H)|$ over $k$-uniform hypergraphs. The Dicke draft's $c^*_k$ ([[S0036]]) is a $\limsup$ of the same ratio, so the two agree once the limit exists. $c^{**}$ controls $c^*$ through [[S0320]].

## Evidence

`writeup/series/06_second_layer.tex`, `writeup/series/06b_two_w_states.tex`, `writeup/series/06d_layer_constants.tex` (Statement sections).

## History

- 2026-10-02 card created from the Dicke series (Notes 6, 6b, 6d).
- 2026-10-05 `lean:` field added: `gamma a b` is `Dicke.Sym.Gamma.gamma`, the stabilizer rank of `tensorP 2 (wVec a) (wVec b)`.
