---
id: S0016
aliases: [S0016]
kind: theorem
title: chi(T^n) >= chi(cat_n) + 1
status: proved
date: 2026-09-19
round: attacks/round16-ideas
uses: [S0001, S0002]
proofs: [attacks/round16-ideas/README.md]
tags: [T-state, cat, lower-bound]
statement_sha: dbb273436de874c0
---

## Statement

For every $n\ge2$, $\chi(T^{\otimes n})\ge\chi(\mathrm{cat}_n)+1$.

## Description

Round-16 pure-math result (no computation). Proof idea: the Galois automorphism $\omega\mapsto-\omega$ of $\mathbb Q(\omega)$ fixes stabilizer states up to sign and swaps the even and odd parts of $T^{\otimes n}$; projecting a decomposition onto even parity gives a decomposition of $\mathrm{cat}_n$, and one term must be lost. Combined with [[S0012]] it gives [[S0017]]. Coordinator-verified in round 16; no separate referee record yet.

## Evidence

`attacks/round16-ideas/README.md` (synthesis section) and the corresponding route file.

## History

- 2026-10-02 card created (seed).
