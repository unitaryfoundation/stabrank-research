---
id: S0722
aliases: [S0722]
kind: theorem
title: e_min(1_{Lambda_2}) = 2 on F_2^6
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0371, S4200, S4230]
related: [S0183, S0726]
proofs: [attacks/round29-depth/06-layer-depth.md, scripts/r29_06_layer.py]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, rank-3]
lean:
statement_sha: 0d96c615b410766f
---

## Statement

On $\mathbb F_2^6$, $e^{\min}(\mathbf 1_{\Lambda_2})=2$. The unique rank-attaining span $V$ ($\dim V=\chi(D^6_2)=3$) has $\lvert\Sigma(V)\rvert=3$ and $L_V/L_S(V)\cong R/\varpi^2$.

## Description

Lower bound: [[S0346]](1) with $\rho_2(\delta_{6,2})=4>3=\chi$ ([[S0342]]). Upper bound: the unique optimal decomposition ([[S0371]]) is a sieve pair on a hyperplane ($\pm\frac12$) minus a point, depth $2$. Exact computation via [[S0101]]: $\varpi^2t\in L_S(V)\not\ni t$, exponents $[0,0,2]$. This meets the rank-3 bound $a_{\max}\le2$ of [[S0183]].

## Evidence

Route file Section 2; `uv run --with numpy python scripts/r29_06_layer.py D62`.

## History

- 2026-10-10 created in round 29 by route 06.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. Same lattice computation by hand: exponents $[0,0,2]$, three rays. Uniqueness rests on S0371, in `uses`; not reproved here. |
- 2026-10-30 Round 36: uses S0346(1) only, which stands in S4200; S0349 was never invoked (referee N47), dropped. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Takes the value $\rho_2(\delta_{6,2})=4$ only, which stands in S4230; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
