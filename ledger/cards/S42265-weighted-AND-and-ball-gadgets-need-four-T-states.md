---
id: S42265
aliases: [S42265]
kind: computation
title: barrier - no vector with the support of the AND state or of the B(3,1) ball, with any weights, is an image of three T states
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42086-and-count-ball
uses: [S42260]
related: [S42086, S42087, S42261]
proofs: [attacks/auto-S42086-and-count-ball/README.md#03-weighted-check, attacks/auto-S42086-and-count-ball/stab_contract.py]
referees: [attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265]
tags: [T-count, barrier, T-state, computation]
statement_sha: 04d3b71724b541ab
---

## Statement

With postselected-Clifford images as in [[S42260]]: no vector on 3 qubits whose support is exactly $\{000,010,100,111\}$, and none whose support is exactly $\{000,001,010,100\}$, is a postselected-Clifford image of $|T\rangle^{\otimes k}$ for any $k\le3$.

## Description

Proposition 7 of the proof file: exhaustive over the 315057600 stabilizer vectors on 6 qubits (`stab_contract.py 3 and support`, no hit), with the reduction to $k=3$ and the contraction form of Lemmas 1 and 2 of [[S42260]]'s proof; the second support is the image of the first under the CNOTs $(a,b,p)\mapsto(a\oplus p,b\oplus p,p)$. Both supports are reached from four $T$ ([[S42260]]).

Reading. A single-term product gadget $\sum_{a,b}w_{ab}|a,b,ab\rangle$ with any nonzero weights, or with nonnegative junk $\sum_jw(a,b,j)|a,b,ab,j\rangle$ (some $w(a,b,j)>0$ for each $(a,b)$), costs four $T$: the price $0.056$ per product in [[S42086]] cannot be lowered by a single-term gadget whose support is that of the AND state. Junk with complex weights that cancel only after composition, and gadgets serving several gates at once, are not covered. Checks are different: [[S42261]].

## Evidence

`attacks/auto-S42086-and-count-ball/README.md#03-weighted-check`, Section 4; run through `scripts/run_capped.py --gib 2` (peak 0.79 GiB).

## History

- 2026-12-02 Computed by agent D (pull request 44); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265`), fresh-context subagent: Correct (support mask, exact-equality hit test, threshold $0.03$ against the norm bound $|\psi(z)|\ge1/8$, CNOT involution for the second support). Minor: Reading narrowed to single-term gadgets with the AND support. Status set to refereed.
