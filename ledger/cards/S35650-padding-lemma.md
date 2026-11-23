---
id: S35650
aliases: [S35650]
kind: lemma
title: padding - three stabilizer states with zero sum put a covering term of dimension n-1 into any decomposition of D^n_3 at cost 3
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35651, S35653, S35655, S35505, S34132]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: []
superseded_by: S35610
tags: [Dicke, third-layer, dimension, padding, adversary]
lean:
statement_sha: a68909fcb98ad8cb
---

## Statement

Let $n\ge4$, $O=\{x\in\mathbb F_2^n:|x|\text{ odd}\}$, and for $\ell\in\mathbb F_2^n$ with $\ell_1=\ell_2=0$ let $\phi_\ell=(-1)^{\ell\cdot x}\mathbf 1_O$. Then $\phi_\ell=\phi_\ell\mathbf 1_{\{x_1=0\}}+\phi_\ell\mathbf 1_{\{x_1=1\}}$, all three are stabilizer states, and the $2^{n-2}$ states $\phi_\ell$ are pairwise non-proportional. Consequently, for every finite set $T$ of stabilizer states with $\delta_{n,3}=\sum_{|x|=3}|x\rangle\in\mathrm{span}\,T$ and every $m\le2^{n-2}$, there is a set $T_m$ of at most $|T|+3m$ stabilizer states with $\delta_{n,3}=\sum_{t\in T_m}c'_tt$, all $c'_t\ne0$, containing $m$ distinct states $\phi_\ell$, each of support dimension $n-1$ and containing every weight-3 point.

## Description

The three-term relation is $\mathbf 1_O=\mathbf 1_{O\cap\{x_1=0\}}+\mathbf 1_{O\cap\{x_1=1\}}$ times a character. Add $\lambda_j$ times the relation for $m$ distinct $\ell_j$; after merging proportional states the coefficient of $\phi_{\ell_j}$ is $c_j+\lambda_j$, nonzero for generic $\lambda_j$. Non-proportionality: $(\ell-\ell')\cdot x$ constant on $O$ forces $\ell-\ell'\in\{0,\mathbf 1\}$, and $\mathbf 1_1=1$.

Use: every statement bounding the dimension of all (or a fixed fraction, or the mean square) of the covering terms in all decompositions collapses to a near-quadratic lower bound ([[S35653]]). Padding is a zero sub-combination; the staircase [[S35655]] gives linearly independent examples.

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.1 (Lemma 1.1).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35610 (referee).
