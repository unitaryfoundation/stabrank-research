---
id: S0125
aliases: [S0125]
kind: proposition
title: sieve tower: rigid spans of dimension M with a_max = 2 log2 M and an integral vector of exchange depth 2 log2 M
status: refereed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100, S0120, S0122, S0123, S0124, S4181]
related: [S0105, S0106, S0131]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N36.md]
superseded_by:
tags: [exact, 2-adic, exchange, rigid, lower-bound]
statement_sha: 6d358671a1767a50
---

## Statement

Let $V_2=\mathrm{span}(\mathbf 1_{\mathrm{odd}},(-1)^{e_2}\mathbf 1_{\mathrm{odd}})\subseteq\mathbb Q(i)^{2^{n_0}}$, $n_0\ge4$, $e_2(x)=\sum_{i<j}x_ix_j$, and $t_2=\mathbf 1_{\{|x|\equiv1\ (4)\}}=\tfrac12(\mathbf 1_{\mathrm{odd}}+(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$. For every $m\ge1$, $V_2^{\otimes m}$ is rigid of dimension $M=2^m$ with $a_{\max}(V_2^{\otimes m})=2m=2\log_2M$, and $t_2^{\otimes m}\in L_{V_2^{\otimes m}}$ has $e^{\min}(V_2^{\otimes m},t_2^{\otimes m})=2\log_2M$.

## Description

$V_2$ is rigid with $a_{\max}=2$ by [[S0110]] and [[S0122]] ($e_2$ on the odd hyperplane is neither affine nor a product of two affine functions for $n_0\ge4$); rigidity and $a_{\max}$ then multiply/add by [[S0123]], [[S0124]]. Doubles the record of [[S0105]] ($\log_2M$) for the exchange-minimal depth attainable in a rigid span, and is the sharp case of the conjecture [[S0131]]. Whether $V_2^{\otimes m}$ is rank-attaining for $t_2^{\otimes m}$ (multiplicativity of $\chi$) is [[S0134]].

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Cor 3.3; round 25 route 01 Prop 4.5, Cor 5.2.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`: level sets of $e_2$ on the odd hyperplane are non-flats for $n_0\ge4$, S0110(iii) gives rigidity and $a_{\max}=2$, S0123/S0124 give the tower; $n_0=4$ values confirmed by `scripts/r28_04_product_rays.py`).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N36.md`): Correct. Neither weight class $1,3$ mod $4$ is a flat for $n_0\ge4$, so $V_2$ is rigid with quotient $R/\varpi^2$; S0123 and S0124 give the tower; coefficients of $t_2^{\otimes m}$ have valuation $-2m$. |
- 2026-10-30 Edge S0110 re-pointed to S4181: clause (iii) with both level sets non-flat, so the false rule is not used; see attacks/round36-referee/Y2-report.md.
