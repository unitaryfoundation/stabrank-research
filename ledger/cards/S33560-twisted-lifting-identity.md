---
id: S33560
aliases: [S33560]
kind: theorem
title: twisted lifting identity - chi(|0>a + |1>b) = min over decompositions of a and per-term Pauli twists of r + chi(b - twisted sum)
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0373]
assumes: []
concludes: []
related: [S33561, S0408, S0314]
proofs: [attacks/round52-first-rungs/31-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/36-referee-31.md]
superseded_by:
tags: [structure, slice-and-lift, technique]
lean:
statement_sha: 614f0dbc21699be5
---

## Statement

Let $a,b$ be vectors on $m$ qubits and $t=|0\rangle\otimes a+|1\rangle\otimes b$. Then $\chi(t)$ is the minimum of $r+\chi\big(b-\sum_{j=1}^rc_j\mu_jP_ju_j\big)$ over $r\ge0$, stabilizer states $u_1,\dots,u_r$ and scalars $c_j$ with $\sum_jc_ju_j=a$, $\mu_j\in\{0,1,i,-1,-i\}$, and Pauli operators $P_j$ on $m$ qubits, where $\chi(0)=0$.

## Description

The exact form of one slice-and-lift step. Lower bound: slice an optimal decomposition of $t$; terms with nonzero $0$-slice give the $u_j$, their $1$-slices are $0$ or $\mu_jP_ju_j$ by [[S0373]](2), and the terms with zero $0$-slice decompose the defect. Upper bound: $|0\rangle u+|1\rangle\mu Pu$ is a stabilizer state ([[S0373]](3)), and the defect is lifted by $|1\rangle\otimes$. [[S0373]](4) is the equality case $\chi(t)=\chi(a)$; the general identity was not in the ledger. With $\mu\equiv0$ it is the Pascal bound $\chi(t)\le\chi(a)+\chi(b)$. Dicke form and consequences: [[S33561]].

## Evidence

`attacks/round52-first-rungs/31-quadratic-third-layer.md`, Section 1.1 (Theorem A).

## History

- 2026-11-22 created in round 52 by line 31.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/36-referee-31.md (fixes listed there).
