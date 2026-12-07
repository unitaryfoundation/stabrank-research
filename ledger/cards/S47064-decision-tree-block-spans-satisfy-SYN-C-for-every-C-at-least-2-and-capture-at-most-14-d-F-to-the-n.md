---
id: S47064
aliases: [S47064]
kind: theorem
title: Decision-tree block spans - spans of the all-ones vector and the indicators of all but one group of leaves of a decision-tree partition of F_2^n into subcubes satisfy SYN_C for every C >= 2 through one coordinate split of defect at most 1, are closed under it, and capture at most 14 d F^n of T^n
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44060-ill-conditioned-spans
uses: [S47062, S44061, S4550, S4554]
assumes: []
concludes: []
related: [S44060, S42941, S42940, S46340, S47061, S47063]
proofs: [attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn]
referees: [attacks/auto-S44060-ill-conditioned-spans/referees.md#05-referee-s47064]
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

Reading of item 2 (referee). "Of the same form" means the span of $\mathbf 1$ and the indicators of the leaves of $\mathcal P$ below the branch $x_j=a$, with the rest of that branch as the exceptional set; the restricted set of leaves can have a single member (already at $n=2$), in which case $\dim W'\le2$ and the recursion stops. A restricted span of dimension at least $3$ always satisfies the Setup. The sentence on [[S46340]] needs $n\ge3$.

Proof sketch. $W$ is exactly the set of functions constant on the blocks of $\mathcal P$ and on $E$, so the defect of $Z_j$ is the number of blocks it cuts. (1) Both children of the deepest common ancestor contain a leaf of $\mathcal P$, so both eigenspaces meet $W$; only the block $E$ can be cut, so the defect is at most $1$ (and $0$ when $E=\emptyset$), and [[S47062]] applies. (2) Restriction and pruning of the tree at $x_j=a$. (3) The pieces satisfy $1\le x_a\le x-1$ and $x_0+x_1\le x+1$, so the potential $2x-3$ drops by at least $1$ per split and there are at most $2d-2$ final pieces, each of dimension at most $2$. A piece of dimension $1$ captures at most $F^n$ (code mass of a product state, [[S4550]] at $l=n$), one of dimension $2$ at most $2F^n/(1-2^{-1/2})$; the orthogonal splitting step is step 1 of the proof of [[S44061]]. [[S4554]] is cited only for the fact that the final pieces are stabilizer spans. A sharper count gives $4(d-1)F^n$.

## Evidence

`attacks/auto-S44060-ill-conditioned-spans/README.md#01-agent-syn`, Section 2 (Theorem 3).

## History

- 2026-12-07 created by agent B (claim PR 207) from the round's agent file 01.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`05-referee-S47064.md`): setup, items 1 to 3 and the [[S46340]] case checked, with $n=2$ and the $n=3$ span of [[S46340]] worked through the full recursion. Remarks applied in the Description: the reading of "of the same form" when the restricted set has one leaf (not a gap: the recursion stops at dimension $2$), $n\ge3$ for the [[S46340]] case, and what [[S4550]], [[S4554]] and [[S44061]] are actually used for.
