---
id: S42094
aliases: [S42094]
kind: conjecture
title: Conj HALF - the support of every postselected-Clifford image of k T states contains, through each of its points, an affine subspace of codimension at most floor(k/2) in its affine hull
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42094-half-cost
uses: [S42260]
related: [S42084, S42089, S42261, S42265, S42086, S42262, S42095, S42096, S42097]
proofs: []
referees: []
tags: [T-count, T-state, barrier, conjecture]
statement_sha: 10fa429ddf9a9cb2
---

## Statement

For a vector $\psi\ne0$ on $s$ qubits that is a postselected-Clifford image of $|T\rangle^{\otimes k}$ (as in [[S42260]]), let $P$ be the affine hull of $\mathrm{supp}\,\psi\subseteq\mathbb F_2^s$. Conjecture: for every $k\ge0$, every such $\psi$ and every $g\in\mathrm{supp}\,\psi$ there is an affine subspace $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$ and $\dim P-\dim B\le\lfloor k/2\rfloor$.

## Description

Checked for $k\le5$ by exact enumeration in pull request 79 (card S42092 there: the maxima are $0,1,1,2,2$). The value $\lfloor k/2\rfloor$ is attained for even $k$ by tensor powers of the two-way check of [[S42261]], and the maximum is superadditive under tensor products.

Why it matters: the output of a synthesis in [[S42084]] is one image of $\tau K$ $T$ states whose support lies in the Hamming ball. Under this conjecture its support contains, at a top-layer point, an affine subspace of dimension at least $K-q-\tau K/2$, where $q$ is the codimension of the hull, and at most $t_K$. With layer density this gives $\tau\ge2(1-\rho)-O(\varepsilon)$ for every synthesis, including those whose branches interfere; today only the nullity bound $\tau\ge0.8026$ of [[S42089]] covers them. A counterexample is a gadget that buys more than one dimension of restriction per two $T$ states, which is what a yes to [[S42084]] needs.

## Evidence

`attacks/auto-S42094-half-cost/README.md` (motivation and method).

## History

- 2026-12-02 Stated by agent B (pull request to follow, round `attacks/auto-S42094-half-cost`).
