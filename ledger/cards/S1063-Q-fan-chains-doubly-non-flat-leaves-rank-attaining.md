---
id: S1063
aliases: [S1063]
kind: question
title: Q - is a full-depth 0/1 vector of a fan chain with doubly non-flat leaves ever rank-attaining (would refute S0925 with linear depth)
status: deprecated
priority: high
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0562, S0920]
related: [S0925, S1060, S1061, S1062, S0627, S0585, S2127, S2128, S2129]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round29-depth/30-referee-23.md]
superseded_by: S2128
tags: [question, chain, 0/1-target, rank-attaining, round29]
lean:
statement_sha: f6989ad6b0f5eb95
---

## Statement

Let $V$ be the span of a same-mode two-strand sign chain ([[S0920]], [[S0562]]) with levels $0,\dots,L$ ($L\ge1$) and linearly independent pieces, whose blocks at levels $1,\dots,L-2$ have affine or quarter steps ($Z\cap T$ a hyperplane or a codimension-$2$ subflat of $T$, one child flat), whose level-$(L-1)$ blocks (the root if $L=1$) have $s$ child flats per strand, and whose $2s$ leaf blocks $T_b$ at level $L$ each have neither level set of $u'_b$ a flat; so $M=\dim V=4L-2+4s$. Is there such a $V$ and a $t\in V\cap\{0,1\}^{2^n}$ with $e^{\min}(V,t)=2(L+1)$ and $\chi(t)=M$? Is there a family of such pairs with $L\to\infty$ and $s=O(L)$?

## Description

A yes to the second question refutes [[S0925]] (depth $2(L+1)$ linear in $M$, about $M/6$ at $s=2L$, in a rank-attaining span of a $0/1$ target), though not [[S0627]], since $t$ may have shallower rank-attaining spans. By [[S1060]] and [[S1061]] a same-mode chain can escape these local rank counts only through doubly non-flat leaves: the spine wastes one dimension per block, and only half-block doubly non-flat leaves whose parent-cell value disagrees with the parent constant over-spend; the fans are the simplest such family. With mixed leaf signs about half of each fan over-spends, so the counts fail once $s\ge2L$ (Sketch, route 23 Section 2). Smallest test cases ([[S1062]]): $L=1$, $s=1$, $M=6$ on $6$ qubits, $t=\mathbf 1_{G_0\times0}-\mathbf 1_{F_2\times0}+\mathbf 1_{Y_1\times1}+\mathbf 1_{Y_2\times1}$ with $Y_a$ a non-flat half of the $3$-flat $T_a$ (depth $4$); $L=2$, $s=4$, $M=22$ on $10$ qubits (depth $6$). A no (a global rank argument across leaves) would be the first proof technique for [[S0925]] beyond local counts.

## Evidence

- `attacks/round29-depth/23-zero-one-shallow.md` Sections 2, 4, 5 (Question 5.1).

## History

- 2026-10-10 created in round 29 by route 23.
- 2026-10-10 refereed by round 29 route 30 (`attacks/round29-depth/30-referee-23.md` Section 4): well-posed, stays `stated`; the consequences for [[S0925]] and [[S0627]] are correct. Fixes before first build: Statement made precise (levels $0..L$, pieces independent, internal steps "affine or quarter" since codimension-$2$ flips need several child flats and break $M=4L-2+4s$; old text in the referee file, Section 7); Description: "the only same-mode chains" and "about $M/6$" made precise. The $M=6$ test case was rebuilt exactly: depth $4$, $\Sigma(V)$ is the piece basis, blockwise bound and S1061 bound both $6=M$.
- 2026-10-14 settled negatively for all $L\ge2$ and all $s\ge1$ by round 30 route 23 (`attacks/round30-structure/23-cell-01-rank.md`, [[S2128]]): by the Truncated-Spine Edge Theorem ([[S2127]]) applied at cut level $k_0=L-2$, every $0/1$ vector $t\in V$ satisfies $\chi(t)\le M-(L-1)<M$ for all $L\ge2$ and all $s\ge1$. Superseded by [[S2128]].
