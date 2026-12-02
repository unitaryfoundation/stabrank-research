---
id: S43421
aliases: [S43421]
kind: computation
title: the commutant relaxation of J_(k,d) is exact at small n - stabilizer tensor powers span exactly the transvection-fixed symmetric tensors for n <= 2, 6 <= t <= 10 and n = 3, t = 6, 7
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-full-commutant-relaxation
uses: [S43420, S42200]
assumes: []
concludes: []
related: [S42202, S42207, S42205, S42204]
proofs: [attacks/auto-S42202-full-commutant-relaxation/relaxation_dims.py, attacks/auto-S42202-full-commutant-relaxation/README.md]
referees: [attacks/auto-S42202-full-commutant-relaxation/referees.md#02-referee-s43421]
superseded_by:
tags: [T-state, polynomial-method, fat-points, clifford-commutant, computation]
lean:
statement_sha: 1b0bbf5dbdb7ca9f
---

## Statement

Let $\mathcal H_t$ be the set of $t\times t$ permutation matrices together with the transvections $T_b(x)=x+\langle b,x\rangle b$ for $b\in\mathbb F_2^t$ with $|b|\in\{6,10\}$. Let $W^{\mathcal H}_t\subseteq\mathrm{Sym}^t(\mathbb C^{2^n})$ be the space of [[S43420]](2) for $\mathcal H=\mathcal H_t$, and $V_t$ the span of the $s^{\otimes t}$ over $n$-qubit stabilizer states $s$. Then $W^{\mathcal H}_t=V_t$ in the following cases:
- $n=1$, $6\le t\le10$, where $\dim V_t=6$;
- $n=2$, $6\le t\le10$, where $\dim V_t=60$;
- $n=3$, $t=6$, where $\dim V_t=1044$;
- $n=3$, $t=7$, where $\dim V_t=1080$.

Consequently, in these cases $J_{k,t-1}$ of [[S42200]] equals the span of the $v\cdot y$ with $v\in W^{\mathcal H}_t$ and $y\in\mathrm{Sym}^{k-t}$, for every $k>t-1$.

## Description

What it says. At every size computed, the containment of [[S43420]] is an equality. The fat-point space of the directional-degree route ([[S42202]], [[S42207]]) is then cut out by a finite set of permutation symmetries that factorize over the qubits, and stabilizer states need not be enumerated.

Method. Work in $\mathrm{Sym}^t$ with an orthonormal multiset basis $B$. For $v\in\mathrm{Sym}^t$, $R(T_b)v=v$ iff $v$ is a $1$-eigenvector of $B^{\mathsf T}R(T_b)B$, because $R(T_b)$ is unitary. By slot symmetry, one $b$ of each weight suffices. The program computes $\dim W^{\mathcal H}_t$ and $\dim V_t$, with the stabilizer states found by breadth-first search over $H$, $S$ and CNOT. Since $V_t\subseteq W^{\mathcal H}_t$ exactly ([[S43420]]), equal dimensions give equality. In the runs with $k\le t$ (the $n=3$ runs) the program also checks $\dim(V_t+W^{\mathcal H}_t)=\dim V_t$ independently. Ranks and the eigenvalue threshold $1-10^{-9}$ are floating point. The check corrects itself: a spurious near-1 eigenvalue would push $\dim W$ above $\dim V$, and a lost one would contradict the exact inclusion. The last sentence of the Statement follows because the span over $W^{\mathcal H}_t=V_t$ is $J_{k,t-1}$ by definition.

What is left. Whether $W_t=V_t$ for all $n$ and $t$. A Gross–Nezami–Walter-type description of the span of stabilizer tensor powers would settle it; it was not located verbatim. Also left is a distance bound that uses this description: the one-frame bound fails at $n=2$ (README section 03).

## Evidence

`relaxation_dims.py`:
- arguments `1 6 7 7 8 8 9 9 10 10 11 10 12` (peak 0.00 GiB);
- arguments `2 6 7 6 8 7 8 7 9 8 9 9 10 10 11` (0.32 GiB);
- arguments `3 6 0` and `3 7 0` with the committed program (peak 1.59 GiB at $t=7$).

At $n=2$, $k=t+1$, $t=7,\dots,10$, the computation also gives $\dim J=150,180,210,240$ and $\mathrm{dist}(T^{\otimes2k},J)=0.320,0.453,0.548,0.621$.

## History

- 2026-12-02 created by agent E (pull request 112).
- 2026-12-02 refereed: a fresh-context referee checked the program's logic line by line and found it Correct with minor remarks (`attacks/auto-S42202-full-commutant-relaxation/referees.md#02-referee-s43421`). Following the remarks: the Method now says which runs check $\dim(V+W)$ and that the computation is floating point; the $n=1$ arguments are given in full; and $n=3$, $t=6$ was rerun with the committed program (same dimension 1044, peak 0.70 GiB). Status set to refereed.
