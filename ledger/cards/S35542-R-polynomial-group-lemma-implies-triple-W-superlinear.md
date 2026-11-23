---
id: S35542
aliases: [S35542]
kind: theorem
title: reduction - PG(beta) with beta < 3 (S34739) gives chi(W_m (x) W_m (x) W_m) >= (m^3/C_0)^(1/beta), hence S34138
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: [S34739]
concludes: [S34138]
related: [S33281, S35543]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: []
superseded_by: S35690
tags: [W-state, product, support-rank, reduction, third-layer]
lean:
statement_sha: 9e462016d34eefba
---

## Statement

If $N(K)\le C_0K^\beta$ for all $K$ with some $\beta<3$ (S34739), then $\chi(W_m\otimes W_m\otimes W_m)\ge(m^3/C_0)^{1/\beta}$ for every $m$; in particular S34138 holds with $\epsilon=3/\beta-1$.

## Description

$W_m^{\otimes3}$ on $3m$ qubits is a combination of $\chi(W_m^{\otimes3})$ stabilizer states, supported on weight-3 strings (one in each block), hence zero on the weights $7,11,\dots$, and nonzero at $m^3$ weight-3 points. So $m^3\le N(\chi(W_m^{\otimes3}))\le C_0\chi(W_m^{\otimes3})^\beta$.

The same one-line argument gives S34138 from line 01's DL$_3$ (S35231, not yet in the ledger; $3m$ vertices and $m^3=(3m)^3/27$ triples) and from PG$_2$ with an exponent $b<2$ (S35225; then $\chi(W_m^{\otimes3})\ge\gamma(m,m)\ge(m^2/C)^{1/b}$). In exponents this is $\beta_3\ge3/a_3$ of line 02 (Proposition 1.10(a)). By S35540 none of these routes can bypass the all-heavy junk corner: in the regime $\gamma(m,m)\le m^{1+o(1)}$ they would all prove JP3 (S35546).

## Evidence

`attacks/round53-pg/10-triple-product.md`, Proposition 1.5(c)-(e).

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35690 (referee).
