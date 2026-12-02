---
id: S42210
aliases: [S42210]
kind: proposition
title: barrier - a form of degree k with degree at most d along every stabilizer direction and k/d > 5/4 is not in the ordinary power I_S^(k-d) of the ideal of the stabilizer points
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-dd-witnesses
uses: [S0001, S42200, S42201]
assumes: []
concludes: []
related: [S42202, S42209]
proofs: [attacks/auto-S42202-dd-witnesses/01-witnesses.md, attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md]
referees: []
superseded_by:
tags: [barrier, polynomial-method, fat-points]
lean:
statement_sha: 4d286a76818e1371
---

## Statement

Let $n\ge1$, $N=2^n$, $I_S\subseteq\mathbb C[x_1,\dots,x_N]$ the homogeneous ideal of forms vanishing at every $n$-qubit stabilizer state, and $t^*$ the least degree of a nonzero form in $I_S$. Then $t^*\ge5$. If $f\neq0$ is a form of degree $k$ in $I_S^{\,k-d}$ (the ordinary power) with $1\le d<k$, then $k/d\le t^*/(t^*-1)\le5/4$. Hence no nonzero form of degree $k$ in $J_{k,d}^\perp$ ([[S42200]]) with $k/d>5/4$ lies in $I_S^{\,k-d}$.

## Description

What it says. Every nonzero element of $I_S^{\mu}$ has degree at least $\mu t^*$, so $k\ge(k-d)t^*$. Forms of $J_{k,d}^\perp$ lie in the symbolic power $I_S^{(k-d)}$ ([[S42200]], Dual form); useful witnesses must use the gap between symbolic and ordinary powers. Products and sums of products of $k-d$ forms vanishing on the stabilizer states, such as the sextics of [[S42201]], are excluded as witnesses beyond ratio $5/4$, whatever else is known about them.

Proof. `01-witnesses.md`, 3.3, for the degree count. $t^*\ge5$: `03-directional-degree.md`, Proposition 2.2 (stabilizer states are a 3-design, so no form of degree at most 3 vanishes on all of them; the fourth moment of Zhu, Kueng, Grassl and Gross gives both Clifford irreducibles of $\mathrm{Sym}^4$ positive weight, so the $s^{\otimes4}$ span $\mathrm{Sym}^4$ and no quartic vanishes). [[S42201]] gives $t^*\le6$.

## Evidence

`attacks/auto-S42202-dd-witnesses/01-witnesses.md`, Section 3.

## History

- 2026-12-02 created by agent E (pull request 24).
