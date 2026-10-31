---
id: S0158
aliases: [S0158]
kind: proposition
title: the deep web meets the cone of every deep point, but cone-local exchange hypotheses cannot bound depth
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0142, S0150, S0151, S0440, S4221, S4234]
related: [S0057, S0209]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by: S4311
tags: [exact, 2-adic, exchange, barrier]
statement_sha: d4efb753c390c27e
---

## Statement

Let $B$ be an exchange-stable rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$, $T$ a threshold, $y\in\mathrm{Deep}_T$ ([[S0054]]), $C_y$ its upper cone and $W_y=\{l:A_l\cap C_y\ne\emptyset\}$. Then $\min_{l\in W_y}\big(v(b_l)+\dim(A_l\cap C_y)\big)\le0$, so the deep web $\{l:v(b_l)<0\}$ meets $C_y$ (with a piece of depth $\ge T-4$ if no low piece meets $C_y$). However, no hypothesis quantified only over sub-webs of $W_y$ bounds the depth of $B$: the sub-sums $w_{W'}$, $W'\subseteq W_y$, are not supported in $C_y$, minimality is silent on the induced decomposition of $\delta_y=\Pi_{C_y}\mathbf 1_{\Lambda_5}$, and the only cone-local consequence of exchange-stability is [[S0153]](5) for sub-webs of $W_y$.

## Description

Prop 4.2 of route 03, from route 06's cone reduction (Prop 4.1, Remarks 4.3–4.4) and [[S0153]]. It settles the brief's "which $W$ at a deep point" question negatively: the deep points certify that depth is present near every layer point, but the exchange hypothesis that implies the goal ([[S0155]]) must be global over the deep web, not local to cones.

## Evidence

`attacks/round25-exchange/03-compression.md` §4, Prop 4.2; `06-projections.md` §4.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §12: Gap. The inequality and the parenthetical (no low piece meets $C_y$ gives a piece of valuation $\le4-T$) are Correct; "so the deep web meets $C_y$" does not follow from the inequality when a low piece meets $C_y$ in a point with integral coefficient (an argument via $\nu_T(y)$ / route 10 Prop 10.9 would be needed); the "However" part is a heuristic remark, not a proved statement. Recommend re-kind as remark or restate. Dependency S0153 is deprecated; re-point to S0440 (item (5) unchanged).

Refuted in round 37: the counterexample is in `attacks/round37-referee/referee-R22.md`, under this card.

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 refereed Gap by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md); status unchanged.
- 2026-10-05 coordinator: uses re-pointed (S0153 -> S0440) after round 26 referee 05 deprecated the old cards (`attacks/round26-towers/05-referee-r25-03.md`).
- 2026-10-31 Edge S0203 re-pointed to S4221: route 06 Remark 4.4 cites only the rank equalities; the Gap of round 26 is unaffected; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 Takes $\mathrm{Deep}_T$ and Thm 10.1(3), in S4234; its sealed text names S0054, read S4234; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R22.md`): Wrong. Inequality and parenthetical stand. "So the deep web meets $C_y$" fails: $n=6$, $T=0$, three integral line pieces, every layer point deep, deep web empty. The "However" part is unproved. |
- 2026-10-31 Deep web need not meet $C_y$: $n=6$, three integral line pieces, $T=0$ (referee R22). Inequality kept, false clause replaced, 'However' dropped in S4311; see attacks/round37-referee/Y15-report.md.
