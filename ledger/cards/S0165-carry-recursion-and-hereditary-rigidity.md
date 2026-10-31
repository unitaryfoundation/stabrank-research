---
id: S0165
aliases: [S0165]
kind: proposition
title: carry recursion; minimality is exactly that every carry is rank-attaining in its class
status: refuted
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0164, S0203]
related: [S0057, S0107, S4212]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md]
superseded_by: S4212
tags: [exact, 2-adic, minimality, exchange]
statement_sha: 16b28299cca51c4f
---

## Statement

With the notation of [[S0164]]: (1) $\varpi c_j=c_{j-1}+\sum_{h\in J_j}g'_hs_h$ with units $g'_h=g_h/\varpi^j$ and $c_{-1}=0$; hence over $\mathbb F_2$ the shadow of each carry is a sum of flat indicators of the next class, $\bar c_{j-1}=\sum_{h\in J_j}\mathbf 1_{A_h}$, in particular $J_0$ is an $\mathbb F_2$-dependence on the whole cube and $\rho_2(\bar c_{j-1})\le|J_j|$. (2) If the decomposition is rank-attaining ($M=\chi(t)$) then $\chi(c_j)=|W_j|$ for every $j<e$, equivalently $\chi(c_j)=\chi(c_{j-1})+|J_j|$ at every level: each carry has the rank-attaining decomposition $W_j$ with coefficients $\varpi^{-(j+1)}g|_{W_j}$ of depth exactly $j+1$.

## Description

Minimality in sub-sum form ([[S0203]], route 06) applied to the valuation filtration. It converts the exchange question [[S0057]] into a statement about carries: a deep sub-web is replaceable iff some carry has rank below its class size. The deep chain's carries are flat indicators (rank 1) and it fails at every level; the mod-4 sieve pair's carry is $2\mathbf 1_{\{|x|\equiv1(4)\}}$ (rank 2) and it survives ([[S0168]]).

Referee note (round 28 route 05): part (1) needs the target $t$ **integral** (the setting of [[S0041]], $t=\mathbf 1_{\Lambda_k}$); for non-integral $t$ the carries are not integral and $J_0$ need not be a dependence ($t=\frac12(s_1+s_2)$ with $A_1\ne A_2$). Part (2) holds for any $t$. "$\rho_2(\bar c_{j-1})$" is the shadow rank of [[S0060]] (least number of flat indicators).

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 3.1.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N62.md`, under this card.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 refereed Correct (after fixes: integrality of $t$ made explicit above), round 28 route 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N62.md`): Wrong. Integrality of $t$ is dropped: for $t=\frac12(\delta_0+\delta_1)$, $n=1$, $J_0$ is no dependence. "Each carry" also fails at the top carry for $t=\mathbf 1_{\Lambda_1}$, $n=2$. Part (2) stands. |
- 2026-10-31 Refuted: integrality dropped and top carry false in (1); counterexamples in attacks/round36-referee/referee-N62.md; successor S4212, see attacks/round36-referee/Y5-report.md.
