---
id: S41813
aliases: [S41813]
kind: theorem
title: Mod-2 self-triorthogonal lift of the partial-swap rate formula
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0300, S41803, S41805, S41806, S41807]
related: [S41804, S41809, S41810, S41814, S41816]
proofs: [attacks/round66-exponent-push/02-structured-weights-and-non-uniform-subsets-in-S41807.md, attacks/round66-exponent-push/03-overlapping-controls-and-signed-T-codes-smashing-tau-to-2.md]
referees: [attacks/round66-exponent-push/20-referee-wave1-records-and-triorthogonal-overlapping-theorems.md, attacks/round66-exponent-push/28-referee1-line11-new-records.md, attacks/round66-exponent-push/29-referee2-line11-new-records.md]
tags: [T-state, lower-bound, exponent, spectral-point, coding, round66]
statement_sha: 23179b9d84d4098f
---

## Statement

Let $C\subseteq\mathbb F_2^L$ be any binary linear **mod-2 self-triorthogonal** code, meaning $C^{\star 2}\subseteq C^\perp$ (equivalently $|x\wedge y\wedge z|\equiv 0\pmod 2$ for all $x,y,z\in C$, with no mod-8 weight divisibility required), and let $b_1,\ldots,b_L$ be positive integers. Set $K=\sum_{i=1}^L b_i$, $T_0=2K+L$, and $\tau=T_0/K$. For $0<u<1$, put $v=\sqrt{1-u^2}$, $\lambda=2(1-v)/(u+v)$, and
$$
I = -\log_2 \mathbb E_{x\in C}\, 2^{-\lambda \sum_{i=1}^L b_i x_i},
$$
with the expectation uniform on $C$. If $0<I'<I$, $R=I'/K$, and $0<v/(1+u-R)<1$, then the exact stabilizer-rank exponent of [[S0300]] satisfies
$$
c_T \;\ge\; \frac{(1-u)R}{\tau(1+u-R)}.
$$

## Description

Relaxes the 8-divisibility (triply-even) hypothesis of [[S41804]] and [[S41807]] all the way down to mod-2 self-triorthogonality $C^{\star 2}\subseteq C^\perp$ at zero extra magic-state cost ($T_0=2K+L$). In the diagonal $T$-phase expansion of the $Z$-checked $|T\rangle/|T^\dagger\rangle$ preparation, the cubic cross-terms cancel modulo $2$ iff $|x\wedge y\wedge z|\equiv 0\pmod 2$, while the remaining linear and quadratic phases ($\equiv 0\pmod 2$ in $\pi/4$ units) are absorbed completely by single-qubit $S$/$Z$ and two-qubit $\mathrm{CZ}$ Clifford gates (using signed $+T/-T^\dagger$ ancillas as needed).

Restricting to positive integer weights $b_i\ge 1$ ensures every coordinate of $C$ participates in the preparation cleanly (avoiding the zero-weight edge case noted in the referee audit). Dropping mod-8 divisibility unlocks the unique rate-$1/2$ mod-2 self-triorthogonal outer glue code $\mathrm{Rep}_2^{\oplus m}$, which drives the $p=9$ punctured-glue world record in [[S41816]].

## Evidence

Proved in `attacks/round66-exponent-push/02-structured-weights-and-non-uniform-subsets-in-S41807.md` (Theorem 4) and `attacks/round66-exponent-push/03-overlapping-controls-and-signed-T-codes-smashing-tau-to-2.md` (Theorem 1), with direct $\mathbb Z/8\mathbb Z$ unsigned and signed verification in `attacks/round66-exponent-push/verify_line11.py`. Independently audited PASS in `attacks/round66-exponent-push/20-referee-wave1-records-and-triorthogonal-overlapping-theorems.md`, `attacks/round66-exponent-push/28-referee1-line11-new-records.md`, and `attacks/round66-exponent-push/29-referee2-line11-new-records.md`.

## History

- 2026-11-28 Adopted double-refereed Round 66 theorem generalizing [[S41807]] to mod-2 self-triorthogonal codes.
