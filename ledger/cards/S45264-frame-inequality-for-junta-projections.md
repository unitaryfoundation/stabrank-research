---
id: S45264
aliases: [S45264]
kind: lemma
title: frame inequality for junta projections - a vector in the sum of the spaces of functions of y_R1, ..., y_Rk has sum of squared norms of its projections onto these spaces at least its squared norm
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: []
assumes: []
concludes: []
related: [S45265, S45266, S45267, S45263]
proofs: [attacks/auto-S43742-tree-lists/README.md#04-frame-inequality]
referees: [attacks/auto-S43742-tree-lists/referees.md#11-referee-s45264]
superseded_by:
tags: [product-list, hitting-family, fourier, frame, NORM-BASED]
lean:
statement_sha: 7dae3dac114ca39e
---

## Statement

For $R\subseteq[n]$ let $J_R\subseteq\mathbb C^{\mathbb F_2^n}$ be the space of functions that depend only on the coordinates in $R$, and $P_R$ the orthogonal projection onto $J_R$, $(P_Rg)(y)=2^{-(n-|R|)}\sum_{y':y'_R=y_R}g(y')$. Let $R_1,\dots,R_k\subseteq[n]$, $k\ge1$, and $v\in J_{R_1}+\dots+J_{R_k}$. Then
$$\sum_{i=1}^k\|P_{R_i}v\|^2\ \ge\ \|v\|^2.$$
More precisely, with $w_S(y)=(-1)^{\sum_{j\in S}y_j}$, $\hat v(S)=2^{-n}\langle w_S,v\rangle$ and $m(S)=\#\{i:S\subseteq R_i\}$: $\hat v(S)=0$ unless $m(S)\ge1$, and $\sum_i\|P_{R_i}v\|^2=2^n\sum_Sm(S)|\hat v(S)|^2$.

## Description

In qubit terms $P_R$ is the identity on the qubits of $R$ and $|{+}\rangle\langle{+}|$ on the others, and the indicator of a subcube with fixed set $R$ lies in $J_R$. So for $v$ in the span of a list of subcube states (product stabilizer states with letters $|0\rangle,|1\rangle,|{+}\rangle$) with fixed sets $R_i$, the union of the $k$ orthonormal bases of subcube states with fixed set $R_i$ has lower frame bound $1$ on $v$. Proof: the $P_R$ are simultaneously diagonal in the Walsh basis, $P_Rw_S=1[S\subseteq R]w_S$.

The frame has $\sum_i2^{|R_i|}$ elements, so this alone gives no extent or fidelity bound. With positivity it gives [[S45265]], and the same diagonalisation gives [[S45266]] and [[S45267]]. The argument needs commuting projections; it does not extend to alphabets with two non-orthogonal free letters on a qubit.

## Evidence

`attacks/auto-S43742-tree-lists/README.md#04-frame-inequality`. Exact check on 494 random families of disjoint subcubes: `attacks/auto-S43742-tree-lists/check_fourier.py`.

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162), status proved.
- 2026-12-03 refereed by a fresh-context referee (`11-referee-S45264`): Correct, no required fixes; it also ran its own exact check on 1200 random pairs with $n\le4$ and notes that the membership hypothesis is needed ($v=w_{\{1,2\}}$, $R_1=\{1\}$, $R_2=\{2\}$). The optional remark (why the averaging operator is the orthogonal projection) was added to the proof. Status refereed.
