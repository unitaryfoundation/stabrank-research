---
id: S42084
aliases: [S42084]
kind: question
title: Q DENSE - can states supported in the Hamming ball and exponentially dense in each layer be made from tau K T states with 0.02298134 - eps > 0.014 tau
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-dense-ball-synthesis
uses: [S0001]
related: [S42161, S42163, S42164, S42085, S42086, S41810]
proofs: []
referees: []
tags: [T-state, exponent, T-count, Dicke]
statement_sha: 9473dce963e0a935
---

## Statement

With $\theta=42895/10^5$, $\alpha=46010/10^5$ and $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$ as in [[S42163]]: are there $\tau>0$ and $\varepsilon\ge0$ with $0.02298134-\varepsilon>0.014\,\tau$ such that, for every sufficiently large even $K$ and every $w\le t_K$, some vector $\phi_{K,w}\in(\mathbb C^2)^{\otimes K}$ with $\mathrm{supp}\,\phi_{K,w}\subseteq\{x:|x|\le t_K\}$ and $|\mathrm{supp}\,\phi_{K,w}\cap\{x:|x|=w\}|\ge2^{-\varepsilon K-o(K)}\binom Kw$ is a sum of $2^{o(K)}$ vectors, each the output (up to a nonzero scalar) of a circuit of Clifford gates, stabilizer ancillas and Pauli postselections applied to $|T\rangle^{\otimes n_K}$ with $n_K\le\tau K+o(K)$?

## Description

A yes gives $c_T\ge(0.02298134-\varepsilon)/\tau>0.014$ through [[S42085]], so [[S41810]]. Compared with [[S42161]]: the support must lie inside the ball (S42161 allows any support of size at most $2^{\beta K}$), but no state has to be nonzero on the whole ball; it suffices to fill each layer up to a factor $2^{-\varepsilon K}$, since coordinate permutations with generic coefficients then cover the ball. A ball-supported answer to S42161 is the case $\varepsilon=0$. The extra room: for $\tau=1$ any $\varepsilon<0.00898$ is allowed.

The sub-case built from AND gadgets is [[S42086]], with the counting bound [[S42088]].

## Evidence

Stated in `attacks/auto-S42161-dense-ball-synthesis/01-dense-relaxation.md`.

## History

- 2026-12-02 Stated by agent B (pull request 37).
