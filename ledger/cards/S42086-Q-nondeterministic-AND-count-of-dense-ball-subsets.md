---
id: S42086
aliases: [S42086]
kind: question
title: Q AND - is a dense subset of the Hamming ball accepted by a nondeterministic XOR-AND circuit with fewer than 0.4104 K AND gates
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-dense-ball-synthesis
uses: []
related: [S42084, S42087, S42088, S42161, S41810]
proofs: []
referees: []
tags: [T-state, exponent, T-count, combinatorics]
statement_sha: e9b021402abbd3b3
---

## Statement

A nondeterministic XOR-AND circuit has inputs $x\in\mathbb F_2^K$ and $y\in\mathbb F_2^g$; its wires are $\mathbb F_2$-affine functions of the inputs and of earlier gate outputs; gate $k$ outputs the product $a_kb_k$ of two wires; it accepts $S=\{x:\exists y$ such that a fixed system of affine conditions on the wires holds at $(x,y)\}$. With $t_K$ as in [[S42163]]: are there $a>0$ and $\varepsilon\ge0$ with $0.02298134-\varepsilon>0.056\,a$ such that, for every sufficiently large even $K$ and every $w\le t_K$, some set $S\subseteq\{x:|x|\le t_K\}$ with $|S\cap\{x:|x|=w\}|\ge2^{-\varepsilon K-o(K)}\binom Kw$ is accepted by such a circuit with at most $aK+o(K)$ product gates?

## Description

A purely classical question. A yes answers [[S42084]] with $\tau=4a$ ([[S42087]], four $T$ per product gate) and so gives $c_T>0.014$. At $\varepsilon=0$ it asks for $a<0.410381$. The counting bound [[S42088]] shows $a\ge0.327614-0.630930\,\varepsilon$ is necessary, so the window is open on both sides. The exact Hamming-weight comparator has $a\approx1$ (Boyar-Peralta: $K-H(K)$ products for the weight).

What is free here and not in the usual multiplicative complexity: conjunction of conditions (postselection) and existential guessing ($y$). So the $\mathbb F_2$-degree bound ($\deg\ge K-t_K$ for the indicator of a nonempty subset of the ball) does not apply.

## Evidence

Stated in `attacks/auto-S42161-dense-ball-synthesis/02-positive-model.md`.

## History

- 2026-12-02 Stated by agent B (pull request 37).
