---
id: S0152
aliases: [S0152]
kind: theorem
title: reduction to totally deep webs: every e_min(t) is the depth of a totally deep exchange-stable web of a modified target
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0141, S0150, S0151]
related: [S0107, S0057, S0112]
proofs: [attacks/round25-exchange/03-compression.md]
referees: [attacks/round26-towers/05-referee-r25-03.md, attacks/round36-referee/referee-N61.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction]
statement_sha: a4877852fb11a677
---

## Statement

Let $t$ be integral with $e=e^{\min}(t)>0$ and $M=\chi(t)$. There are $m\le M$, stabilizer states $r_1,\dots,r_{M-m}$, coefficients $c_j\in R=\mathbb Z[i]_{(1+i)}$ and an integral vector $t^\ast=t-\sum_{j\le M-m}c_jr_j$ with $\chi(t^\ast)=m$, $e^{\min}(t^\ast)=e$, and an exchange-stable, totally deep, rank-attaining decomposition $t^\ast=\sum_{l\in W}b_ls_l$ of depth $e=e^{\min}(V_W,t^\ast)$.

## Description

Thm 3.3 of route 03: take an exchange-stable decomposition of $t$ ([[S0151]]), let $W$ be its pieces with non-integral coefficients and $t^\ast$ its sum; integrality of the other coefficients makes $t^\ast$ integral, and [[S0151]] applied to the sub-web gives the rest. It turns the question "how deep must an optimal decomposition of $\mathbf 1_{\Lambda_5}$ be" ([[S0112]]) into "how deep can a totally deep exchange-stable web be in terms of its size", a statement about arbitrary integral targets in which the layer plays no role; the layer re-enters only through the exact residual when the bound is used ([[S0155]]). The profile of such webs is [[S0153]].

## Evidence

`attacks/round25-exchange/03-compression.md` §3.1, Thm 3.3.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §2: Correct. Note: $t^\ast$ is $R$-integral (odd denominators possible); multiplying by an odd unit makes it $\mathbb Z[i]$-integral without changing rank-attainment, exchange-stability or valuations. Referee note (§13): by route 02's S0381, (E$^\ast_f$) for nondecreasing $f\ge0$ is equivalent to $A(M)\le f(M)$; the class of totally deep exchange-stable webs of modified targets is, for depth versus size, exactly the class of lattice-deep vectors of arbitrary spans, so this reduction does not convert the question into one where minimality can help (the Description's emphasis on minimality is overstated; the statement is unaffected).

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 refereed Correct by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N61.md`): Correct. Take $W=\{l:v(b_l)<0\}$ in an exchange-stable $B$. Since $e>0$ the maximum depth lies in $W$; the rest is S0151 applied to the sub-web. "Integral" is $R$-integral, as in S0100. |
- 2026-10-31 Per attacks/round36-referee/referee-N61.md, S0101 is listed and never invoked.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
