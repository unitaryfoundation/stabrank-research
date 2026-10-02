---
id: S0032
aliases: [S0032]
kind: proposition
title: stabilizer fidelity F(W_n) = 9/(4n)
status: proved
date: 2026-09-08
round: attacks/round3-W
uses: [S0001, S0004]
proofs: [writeup/wstate/main.tex]
tags: [W-state, fidelity]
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
