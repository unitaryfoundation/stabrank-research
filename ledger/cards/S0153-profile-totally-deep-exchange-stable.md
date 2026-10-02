---
id: S0153
aliases: [S0153]
kind: proposition
title: profile of a totally deep exchange-stable web (parity, even-cover top level, minors, test vector, no cheap sub-sum)
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0053, S0101, S0241, S0142, S0144, S0145, S0150, S0151, S0152, S0203]
related: [S0057, S0209]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, barrier]
statement_sha: db98acbb3b0b43e3
---

## Statement

Let $t^\ast=\sum_{l\in W}b_ls_l$ be a totally deep exchange-stable rank-attaining decomposition of an integral $t^\ast$, of depth $e$, $m=|W|$. Then: (1) $\mu_W\ge2$ on $\bigcup_WA_l$ and at every point the number of pieces attaining the minimal valuation is even; (2) the deepest level is an even cover, so $\rho_2(W)<m$; (3) every nonsingular $m\times m$ minor has $v(\det)\ge e$, hence $m\ge e/\log_2\max\mu_W$, and $\max\mu_W\ge3$ if $e>2$; (4) there is $\phi\in R^{2^n}$ with $\phi(s)\in\varpi^eR$ for every stabilizer state $s\in V_W$ and $\phi(t^\ast)$ a unit; (5) no sub-web of size $\ge2$ has a sum proportional to a stabilizer state, none satisfies [[S0143]](1)–(3), and every $Z$-type $P$-invariant sub-web $W'$ has $e(b|_{W'})=\max_\pm e^{\min}(\Pi_\pm w_{W'})$; (6) along every minimal pair with a ratio flip and excess $\ge3$, a third piece sits one or two valuations higher.

## Description

Cor 3.4 of route 03: [[S0107]] (route 01's anatomy of the deep web) with minimality added through [[S0151]]–[[S0152]], plus [[S0144]], [[S0145]], [[S0203]]. This is the complete list of necessary conditions known for an obstruction to the exchange programme; (3) is the Cramer/minor bound and, by the user's linear-horizon theorem (stabrank_research/paper/twoadic-note.tex, Aug 2026, unrefereed), cannot give more than $e\le m\log_2\max\mu$.

## Evidence

`attacks/round25-exchange/03-compression.md` §3.1, Cor 3.4; §3.2–3.3 for the test against known adversaries.

## History

- 2026-10-02 coordinator: dependency S0107 replaced by its corrected successor S0241 (S0107 deprecated by referee 08; the unit-normalised test-vector clause (5) is not used here in that form — referee to confirm).

- 2026-10-02 created and proved in round 25 by agent 03.
