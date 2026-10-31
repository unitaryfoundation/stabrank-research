---
id: S0032
aliases: [S0032]
kind: proposition
title: stabilizer fidelity F(W_n) = 9/(4n)
status: refereed
date: 2026-09-08
round: attacks/round3-W
uses: [S0001, S0004]
proofs: [writeup/wstate/main.tex]
tags: [W-state, fidelity]
referees: [attacks/round36-referee/referee-N75.md]
statement_sha: 736c67d80132ad4b
---

## Statement

For $n\ge3$ the stabilizer fidelity $F(W_n)=\max_s|\langle s|W_n\rangle|^2$ over stabilizer states $s$ equals $9/(4n)$.

## Description

Used with [[S0030]] to show $W_n$ is a family where fidelity and rank are both linear, so the fidelity–rank conjecture survives ($\delta_k\le F(W_{2k})=9/(8k)$). Appears in the W paper; no separate referee record on `main`.

## Evidence

`writeup/wstate/main.tex`.

## History

- 2026-10-02 card created (seed).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N75.md`): Correct. Affine independence of the $e_i$ and Cauchy-Schwarz give $(d+1)^22^{-d}/n$, maximal at $d=2$; the uniform state on $\{e_1,e_2,e_3,e_1+e_2+e_3\}$ attains it. |
