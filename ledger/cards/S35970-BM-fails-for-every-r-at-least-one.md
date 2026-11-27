---
id: S35970
aliases: [S35970]
kind: proposition
title: BM fails for every r >= 1 - a three-term lifted padding vanishes on the whole support of a D-dimensional term while each signed Pauli of X-weight at least 3 fixing that term fixes at most one other term
status: proved
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001]
assumes: []
concludes: []
related: [S35824, S35825, S35822, S34250]
proofs: [attacks/round54-second-layer/06-referee-02.md]
referees: []
superseded_by:
tags: [cancellation, alignment, counterexample, padding, second-layer]
lean:
statement_sha: 4e3799ded52dd65d
---

## Statement

Let $D\ge3$, $n=2D$, write points of $\mathbb F_2^n$ as $(x,y)$ with $x,y\in\mathbb F_2^D$, and put $t=\mathbf 1_{y=0}$, $u_1=\mathbf 1_{x_1=0}$, $u_2=\mathbf 1_{x_1=1}(-1)^{x\cdot y}$. These are pairwise non-proportional stabilizer states, $t-u_1-u_2$ vanishes on the support $\{y=0\}$ of $t$ (of dimension $D$), and every Hermitian Pauli operator $Q$ with $X$-part of Hamming weight at least $3$ and $Qt=t$ satisfies $|\{u\in\{t,u_1,u_2\}:Qu=u\}|\le2$; moreover no Hermitian Pauli operator of $X$-weight at least $3$ has all three states as eigenvectors with the same eigenvalue. Consequently the statement of S35824 fails for every $r\ge1$ (with $K=3$, $W$ the whole support of $t$, and $D$ arbitrary). For $r\ge2$ the plain padding $|+\rangle^{\otimes D}=\mathbf 1_{x_1=0}+\mathbf 1_{x_1=1}$ already suffices.

## Description

Refutes the bounded-multiplicity statement BM ([[S35824]]) of round 54 line 02 at every $r\ge1$; its $r=0$ case is [[S35822]] and stands. Proof: the Hermitian stabilizers of $t=|+\rangle^{\otimes D}|0\rangle^{\otimes D}$ are $Q_{a,b}=X^{(a,0)}Z^{(0,b)}$; $Q_{a,b}u_1=u_1$ iff $a_1=0$, $b=0$, and $Q_{a,b}u_2=(-1)^{(a+b)\cdot y}[a_1=0]\,u_2$, which is $u_2$ iff $a_1=0$, $b=a$; both force $a=0$. Any other Pauli either has $t$ as a $-1$ eigenvector (then the same computation applies) or does not have $t$ as an eigenvector.

Mechanism: both halves are aligned with $t$ along the same $X$-parts ($\dim\mathrm{Inv}=D-1$ for each, [[S34250]](a)), but the common stabilizers need different $Z$-parts, so no single Pauli fixes both. So exact cancellation on a large face is compatible with Pauli multiplicity $2$ at bounded $K$. A projection by one Pauli removes at most two of the three terms, which is why such configurations do not feed the reduction [[S35825]]. Any repair of BM has to use optimality or the target. The calibration in the S35824 Description ("a counterexample needs polynomially many pieces") is false: three terms suffice.

## Evidence

`attacks/round54-second-layer/06-referee-02.md`, Section 1.8 (example, verification of the hypothesis, remarks).

## History

- 2026-11-22 created in round 54 by referee A of line 02 (file 06).
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
