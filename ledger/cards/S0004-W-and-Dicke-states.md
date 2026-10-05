---
id: S0004
aliases: [S0004]
kind: definition
title: W_n and Dicke states D^n_k
status: stated
date: 2026-09-08
round: attacks/round3-W
uses: [S0001]
tags: [definition, W-state, Dicke]
lean: defined: Dicke.DickeShared.dickeVec, Dicke.W.Statement.wVec
statement_sha: 61e27c5fe0d7a0f0
---

## Statement

$D^n_k\propto\sum_{x\in\mathbb F_2^n,\ |x|=k}|x\rangle$ is the $n$-qubit Dicke state of weight $k$, and $W_n=D^n_1$.

## Description

Test family for the fidelity–rank question: $W_n$ has linear rank ([[S0030]]), $D^n_2$ is conjecturally quadratic, the top layer $D^n_{n/2}$ is exponential. Many lower-bound techniques are calibrated on this family before being tried on $T^{\otimes n}$.

## Evidence

`attacks/round3-W/00-brief.md`, `attacks/round4-D/00-brief.md`.

Lean: `dickeVec n k` (the unnormalized layer indicator) in `lean/Dicke/DickeShared.lean`; `wVec n = dickeVec n 1` in `lean/Dicke/W/Statement.lean`.

## History

- 2026-10-02 card created (seed).
- 2026-10-05 `lean:` field added (defined).
