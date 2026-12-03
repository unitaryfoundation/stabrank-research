---
id: S44060
aliases: [S44060]
kind: conjecture
title: Conj SYN_16 - every large stabilizer span has a frame, hull or syndrome-split certificate of degree 16
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S42941-small-d-capture
uses: [S0001]
assumes: []
concludes: []
related: [S42941, S42940, S43822, S43742, S4550, S4554]
proofs: []
referees: []
superseded_by:
tags: [conjecture, capture, conditioning, T-state, open]
lean:
statement_sha: 1e5c75401f852356
---

## Statement

Let $F=\cos^2(\pi/8)$ and $\xi=1/F$. There is $d_0$ such that every subspace $W\subseteq(\mathbb C^2)^{\otimes n}$ spanned by stabilizer states, of dimension $d\ge d_0$ and on any number $n$ of qubits, has at least one of the following:
- (a) a list $B$ of unit stabilizer states lying in $W$ and spanning $W$ with $|B|\le d^{16}\lambda^+(G_B)$, where $\lambda^+(G_B)$ is the least nonzero eigenvalue of the Gram matrix of $B$;
- (b) a stabilizer code of dimension $2^D$ containing $W$ with $\xi^D\le d^{16}$;
- (c) a signed abelian Pauli group $A=\langle a_1,\dots,a_r\rangle$ with $-I\notin A$ such that, with $P_\sigma=\prod_j\frac12(I+\sigma_ja_j)$ for $\sigma\in\{\pm1\}^r$, every $P_\sigma W$ has dimension less than $d$ and $\sum_\sigma(\dim P_\sigma W)^{16}\le d^{16}$.

## Description

SYN_16 implies CAP_16 ([[S42941]]) by [[S44061]]. The capture of $T^{\otimes n}$ is bounded through (a) by the frame inequality, through (b) by code capture ([[S4550]]), and through (c) by induction on the dimension, since the syndrome images $P_\sigma W$ are orthogonal stabilizer spans whose sum contains $W$.

It is weaker than IN-SPAN ([[S43822]]) at matching degree: IN-SPAN with degree $C'<15$ gives (a) for all large $d$. It also admits spans with no good frame inside, provided they have a hull of dimension $2^{O(\log d)}$ or a balanced split.

The one-Pauli case of (c) is a *two-sided heavy Pauli*: a signed Pauli $g$ whose two eigenspaces each meet $W$ in dimension at least $(1-2^{-1/16})d=0.0424\,d$.

Spans invariant under a Pauli $g$ split at no cost. Otherwise, a term that is not an eigenstate of $g$ is counted in both halves of the split.

## Evidence

`attacks/auto-S42941-small-d-capture/README.md#01-syndrome-split`, Definition and Remarks.

## History

- 2026-12-03 stated by agent C (claim S42941, PR 127). Drafted as S43900; renumbered before merge because PR 125 used S43900 on main. Ids now from S44060-S44099. The Statement is unchanged.
