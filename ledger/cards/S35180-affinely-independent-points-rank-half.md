---
id: S35180
aliases: [S35180]
kind: lemma
title: affinely independent points - N affinely independent points of F_2^n with unit coefficients have stabilizer rank exactly ceil(N/2); hence chi(1_J) >= ceil(|R|/2) for every affinely independent hyperplane section R of a point set J
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030]
related: [S35122, S35123, S35181, S34760]
proofs: [attacks/round52-first-rungs/numerics/NC4-referee.md]
referees: []
superseded_by:
tags: [W-state, junk, cleaning, lower-bound]
lean:
statement_sha: 80dfcb6928f594e0
---

## Statement

Let $R\subseteq\mathbb F_2^n$ be a set of $N\ge1$ affinely independent points, i.e. no nonempty subset of even size sums to $0$. Then $\chi\big(\sum_{p\in R}|p\rangle\big)=\lceil N/2\rceil$. Consequently, take a finite $J\subseteq\mathbb F_2^n$, a linear functional $\varphi$ and $\beta\in\mathbb F_2$. If $R=\{p\in J:\varphi(p)=\beta\}$ is affinely independent, then $\chi\big(\sum_{p\in J}|p\rangle\big)\ge\lceil|R|/2\rceil$.

## Description

Upper bound: any two points form a 1-flat, so pair them up and keep one single point if $N$ is odd. Lower bound: the vectors $(p,1)\in\mathbb F_2^{n+1}$, $p\in R$, are linearly independent. Tensoring with $|1\rangle$ preserves rank, and restricting to $x_{n+1}=1$ undoes it. Extend them to a basis and let $A\in GL_{n+1}(\mathbb F_2)$ send them to $e_1,\dots,e_N$. The permutation $|x\rangle\mapsto|Ax\rangle$ is a CNOT circuit, so the rank equals $\chi(\mathbf 1_{E_N}\otimes|0\rangle^{\otimes(n+1-N)})=\chi(W_N)=\lceil N/2\rceil$ ([[S0030]]). The consequence holds because restricting to an affine hyperplane maps stabilizer states to stabilizer states or $0$.

The class contains $W_N$ (linearly independent points) and $g_{N-1}=W_{N-1}+|0\rangle$ of the round-3 proof of [[S0030]]. For a 0/1 junk set it is the right form of the "restrict and read off a $W$" bound: one restriction may keep a set that is only affinely independent. Applications: the junk of a connected star tile of odd order $m$ is affinely independent, so its rank is $\frac{m+1}2$ ([[S35181]]). For PG(3,2) stars ([[S35123]]) the exhaustive version over all $(\varphi,\beta)$ gives 5, the value already proved there.

## Evidence

`attacks/round52-first-rungs/numerics/NC4-referee.md` Section 3. The exhaustive restriction bound is computed by `numerics/nc4r_pg.py`, with values 4, 3, 5, 6 for the star junk of $K_7$, $K_8-M$, $K_9-C_9$ and $2K_7$, and 5 for the three PG(3,2) families.

## History

- 2026-11-22 created in round 52 by the NC4 referee (fix card for S35122).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
