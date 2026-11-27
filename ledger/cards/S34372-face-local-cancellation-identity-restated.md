---
id: S34372
aliases: [S34372]
kind: proposition
title: face-local cancellation, a stabilizer state with linear support of dimension D minus D coordinate-cut pieces of itself is the point mass at 0
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S33564, S34131, S34134, S34135]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md, attacks/round52-first-rungs/56-referee-47.md]
referees: []
superseded_by:
tags: [Dicke, junk, barrier, third-layer]
lean:
statement_sha: dd7ef8aad7fd4613
---

## Statement

Let $s$ be a stabilizer state on $m$ qubits whose support is a linear subspace $U\le\mathbb F_2^m$ of dimension $D$, with $s(0)=1$. Let $p_1,\dots,p_D$ be coordinates on which the projection $U\to\mathbb F_2^{\{p_1,\dots,p_D\}}$ is bijective, and $C_i=\{u\in U:u_{p_1}=\dots=u_{p_{i-1}}=0,\ u_{p_i}=1\}$. Then $C_1,\dots,C_D$ partition $U\setminus\{0\}$, each $s\cdot\mathbf 1_{C_i}$ is a stabilizer state, and $e_0=s-\sum_{i=1}^Ds\cdot\mathbf 1_{C_i}$.

## Description

Replaces the proposed card S34134 of line 47. Its Statement wrote the term as $\omega^q\mathbf 1_U$ with $q$ $\mathbb Z_4$-valued and $\omega$ undefined. In [[S0001]] $\omega$ is the $T$ phase $e^{i\pi/4}$, for which that expression is not well defined. The intended phase is $i^{q}$. The proof uses only that $s$ is a stabilizer state with support $U$: each $s\cdot\mathbf 1_{C_i}$ is the image of $s$ under the projectors $\frac12(1\pm Z_p)$ that cut out $C_i$, and it is nonzero because $C_i\ne\emptyset$.

Use at the third layer. On a triple face $F_\tau$ the target $\delta_{n,3}$ restricts to the point mass at $\mathbf 1_\tau$. A covering term restricts to such an $s$ (after normalising the phase at $\mathbf 1_\tau$), with $D=\dim(A\cap F_\tau)$. Lifted by $|111\rangle_\tau$, the $D$ pieces are supported at weights $\ge4$ and cover no triple. This is the sharpness case of the Jamison junk lemma [[S33564]]: a sole cover of $\tau$ needs at least $D$ other terms meeting $F_\tau$, and $D$ suffice on the face. Heuristic reading, not a theorem: junk charges computed one face at a time are at most $D\le n-3$ per face, so a superlinear bound must use that the same coefficients cancel junk on many faces at once ([[S34131]], [[S34135]]).

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C5; checked in `attacks/round52-first-rungs/56-referee-47.md`, 4.1.

## History

- 2026-11-22 created in round 52 by referee line 56, as the restated form of S34134 (line 47).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
