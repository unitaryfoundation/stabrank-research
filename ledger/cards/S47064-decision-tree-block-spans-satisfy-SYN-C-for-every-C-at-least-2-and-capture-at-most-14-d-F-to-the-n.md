---
id: S47064
aliases: [S47064]
kind: theorem
title: Decision-tree block spans - spans of the all-ones vector and the indicators of all but one group of leaves of a decision-tree partition of F_2^n into subcubes satisfy SYN_C for every C >= 2 through one coordinate split of defect at most 1, are closed under it, and capture at most 14 d F^n of T^n
status: proved
priority: normal
date: 2026-12-07
round: attacks/auto-S44060-ill-conditioned-spans
uses: [S47062, S44061, S4550, S4554]
assumes: []
concludes: []
related: [S44060, S42941, S42940, S46340, S47061, S47063]
proofs: [attacks/auto-S44060-ill-conditioned-spans/01-agent-syn.md]
referees: []
superseded_by:
tags: [conditioning, capture, stabilizer-geometry, syndrome-split, T-state]
lean:
statement_sha: 7e8e61f0e36419b6
---

## Statement

- Setup. Let $\mathcal T$ be a decision tree on $\mathbb F_2^n$: internal nodes query coordinates not queried by an ancestor, and the leaves are subcubes partitioning $\mathbb F_2^n$. Split the leaves into a set $\mathcal P$ with $|\mathcal P|\ge2$ and the rest, with union $E$. Let $W=\mathrm{span}(\{\mathbf 1_{\mathbb F_2^n}\}\cup\{\mathbf 1_P:P\in\mathcal P\})$, of dimension $d=|\mathcal P|+[E\ne\emptyset]$.
- 1. Let $j$ be the coordinate queried at the deepest common ancestor of $\mathcal P$. Then $Z_j$ has defect at most 1 on $W$ and both of its eigenspaces meet $W$. So if $d\ge3$, $\langle Z_j\rangle$ is a certificate of type (c) of [[S44060]] of every degree $C\ge2$.
- 2. Each image $\frac12(I\pm Z_j)W$ is $|a\rangle_j\otimes W'$, with $W'$ of the same form for the restricted tree on the other $n-1$ coordinates.
- 3. $\|P_W|T\rangle^{\otimes n}\|^2\le14\,d\,F^n$, where $|T\rangle$ is the magic state of [[S42940]] and $F=\cos^2(\pi/8)$.
The span of [[S46340]] is the case of the first-one tree with $E=\{0,e_1,e_2\}$.

## Description

What it says. A structured class that contains the IN-SPAN counterexample [[S46340]] satisfies SYN_C for every $C\ge2$, and the class is closed under the certifying split, so the induction of [[S44061]] runs inside it and gives capture linear in $d$, far better than the degree-16 bound of CAP_16 ([[S42941]]). With $k$ exceptional groups of leaves the same split works as long as $k\lesssim1.19\,d^{15/16}$ ([[S47062]]).

What it does not say. Partitions of $\mathbb F_2^n$ into subcubes that are not decision trees ("spread" block spans, where every coordinate is free in most blocks) are not covered; single $Z_j$ splits provably fail there (pointer, Lemma 6), and mixed abelian groups are not handled. Whether such spans, or sums of Clifford images of [[S46340]] spans, defeat SYN_16 is open.

Proof sketch. (1) Below the deepest common ancestor the members of $\mathcal P$ separate by $x_j$; only $E$ and $\mathbf 1$ can straddle, which gives defect at most $1$ via [[S47062]]. (2) Restriction of the tree to $x_j=a$. (3) Induction along (2) with a potential function, using the code mass of product states ([[S4550]]) and the Pauli-recursion bookkeeping of [[S4554]].

## Evidence

`attacks/auto-S44060-ill-conditioned-spans/01-agent-syn.md`, Section 2 (Theorem 3).

## History

- 2026-12-07 created by agent B (claim PR 207) from the round's agent file 01.
