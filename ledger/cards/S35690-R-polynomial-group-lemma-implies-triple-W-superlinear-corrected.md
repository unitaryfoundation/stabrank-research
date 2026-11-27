---
id: S35690
aliases: [S35690]
kind: theorem
title: reduction (corrects S35542) - PG(beta) with beta < 3 (S34739) gives chi(W_m (x) W_m (x) W_m) >= (m^3/C_0)^(1/beta), hence S34138 with every eps < 3/beta - 1
status: proved
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: [S34739]
concludes: [S34138]
related: [S35542, S33281, S35543]
proofs: [attacks/round53-pg/10-triple-product.md, attacks/round53-pg/14-referee-10.md]
referees: []
superseded_by:
tags: [W-state, product, support-rank, reduction, third-layer]
lean:
statement_sha: 47460e8532103a02
---

## Statement

Let $N(K)$ be the supremum, over all $n$, all sets of at most $K$ stabilizer states on $n$ qubits and all coefficients for which the combination vanishes on $\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$, of the number of weight-3 points where the combination is nonzero (as in S34739). If there are $\beta<3$ and $C_0>0$ with $N(K)\le C_0K^\beta$ for all $K\ge1$, then $\chi(W_m\otimes W_m\otimes W_m)\ge(m^3/C_0)^{1/\beta}$ for every $m\ge1$. Consequently, for every $\epsilon$ with $0<\epsilon<3/\beta-1$, $\chi(W_m\otimes W_m\otimes W_m)\ge m^{1+\epsilon}$ for all large $m$, so S34138 holds.

## Description

Corrected form of S35542. That card claims S34138 with $\epsilon=3/\beta-1$ exactly, which needs $\chi(W_m^{\otimes3})\ge m^{3/\beta}$ and follows only when $C_0\le1$. The proof is unchanged. $W_m^{\otimes3}$ on $3m$ qubits (three blocks of $m$) is supported on weight-3 strings, so it vanishes on the weights $7,11,\dots$. An optimal decomposition is therefore a set of $\chi(W_m^{\otimes3})$ stabilizer states with coefficients that vanish there and are nonzero at $m^3$ weight-3 points. Hence $m^3\le N(\chi(W_m^{\otimes3}))\le C_0\chi(W_m^{\otimes3})^\beta$. The constant is absorbed for large $m$ because $\epsilon<3/\beta-1$. The same one-line argument gives S34138 from line 01's DL$_3$ (S35231) and from PG$_2$ with an exponent below $2$ (S35225), with the same loss in $\epsilon$.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Proposition 1.5(c); exponent clause corrected in `attacks/round53-pg/14-referee-10.md` (S35542 entry).

## History

- 2026-11-22 created in round 53 by referee 14 as the corrected form of S35542 (S35542 should get `superseded_by: S35690` if adopted, or be dropped).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): [[S34739]] is deprecated, so this reduction no longer bears on an open card.
