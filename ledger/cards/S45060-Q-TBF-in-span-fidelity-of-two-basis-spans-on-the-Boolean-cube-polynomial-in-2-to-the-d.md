---
id: S45060
aliases: [S45060]
kind: question
title: Q TBF - does every unit vector of a span of computational and Hadamard basis states on d qubits have overlap at least A^(-1) 2^(-Cd) with a stabilizer state lying in that span
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S44540-two-lagrangian-in-span
uses: [S0001]
related: [S44540, S45061, S45062, S45063, S43461, S44860]
proofs: []
referees: []
superseded_by:
tags: [conditioning, stabilizer-geometry, question, open]
lean:
statement_sha: 7bb1c6bdffd9a19a
---

## Statement

For $S,T\subseteq\mathbb F_2^d$ let $V_{S,T}=\mathrm{span}\{|x\rangle:x\in S\}+\mathrm{span}\{H^{\otimes d}|y\rangle:y\in T\}\subseteq(\mathbb C^2)^{\otimes d}$. Are there constants $A\ge1$ and $C\ge0$ such that for every $d\ge1$, all $S,T\subseteq\mathbb F_2^d$ and every unit vector $w\in V_{S,T}$, some unit stabilizer state $s$ on $d$ qubits lying in $V_{S,T}$ has $|\langle s|w\rangle|^2\ge A^{-1}2^{-Cd}$?

## Description

**TBF** ("two-basis fidelity") is the local form of in-span fidelity on two-Lagrangian lists. The bound is polynomial in the dimension $2^d$, not in $|S|+|T|$.

**Where it sits.**
- TBF with $(A,C)$ implies [[S45061]] (IN-FID on lists with at most two Lagrangians) with $(\max(A,2),\max(2,2C+1))$, by S45062.
- Conversely [[S45061]] with $(A,C)$ implies TBF with $(2^CA,C)$, by S45063. So TBF, [[S45061]], and IN-FID restricted to two Lagrangians are one question up to constants. [[S44540]] implies it.

**What is known** (`attacks/auto-S44540-two-lagrangian-in-span/README.md`, Log and section 01).
- The list $\{|x\rangle\}_S\cup\{H^{\otimes d}|y\rangle\}_T$ alone gives $F\ge(1-c)/(|S|+|T|)$, with $c$ the Friedrichs cosine of the two blocks (angle lemma of [[S43461]]). If $S$ is a coset, $1-c>1/(4|T|)$.
- Numerically the least $1-c$ over full-span pairs falls faster than any fixed power of $2^d$ up to $d=7$. Basis closure and period reduction do not repair this (tensor-with-coset and one-point perturbations). So a proof of TBF must use stabilizer states of $V_{S,T}$ outside the list, such as CSS coset states with character phases.
- Exhaustive search over all stabilizer states at $d=3,4$, with hill climbing over $(S,T)$, found least in-span fidelities $0.32$ and $0.19$. This is numerical evidence only.

## History

- 2026-12-03 stated by agent E (claim S44540, PR 157).
