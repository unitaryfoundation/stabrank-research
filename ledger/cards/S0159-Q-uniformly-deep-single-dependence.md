---
id: S0159
aliases: [S0159]
kind: question
title: do hereditarily rigid uniformly deep webs with a single extra F2-dependence have depth at most 2?
status: stated
priority: parked
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0140, S0443, S4181, S4224]
related: [S0147, S0053]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, F2-dependence, open]
statement_sha: 47a5c4efe474f8b1
---

## Statement

Let $W$ be a hereditarily rigid ([[S0140]]) web of independent stabilizer pieces with unit coefficients $g_l$ whose sum $\sum_Wg_ls_l$ lies in $\varpi^dR^{2^n}$ (uniformly deep of depth $d$), and with exactly one $\mathbb F_2$-dependence among the indicators $\mathbf 1_{A_l}$ ($\rho_2(W)=|W|-1$). Is $d\le2$?

## Description

Question 2.12 of route 03. True for $|W|=2$ ([[S0110]]) and for the triangle ([[S0148]]); by [[S0148]] the dependence is then the all-ones vector (every point covered an even number of times) and by [[S0145]] every minimal pair has constant phase ratio where it cancels to order $\ge3$. The question is whether this forces a proportionality among rows, i.e. a linear dependence or a stabilizer sub-sum. A positive answer would prove the single-dependence case of the exchange lemma for the first valuation jump; the deep chain shows the answer is "no" without hereditary rigidity.

## Evidence

`attacks/round25-exchange/03-compression.md` §2.3.

## History

- 2026-10-02 created in round 25 by agent 03.
- 2026-10-05 coordinator: uses re-pointed (S0145 -> S0441, S0148 -> S0443) after round 26 referee 05 deprecated the old cards (`attacks/round26-towers/05-referee-r25-03.md`).
- 2026-10-12 parked by the coordinator (ledger review): a question of the round-25 exchange programme, whose aim, the universal exchange law, is refuted ([[S0664]]); no open card depends on it.
- 2026-10-30 Edge S0110 re-pointed to S4181: only the case $|W|=2$ of the question is cited, depth at most 2; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 Edge S0441 re-pointed to S4224: the question cites only the constant-ratio clause, which stands; see attacks/round36-referee/Y6-report.md.
