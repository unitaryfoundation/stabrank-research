---
id: S0141
aliases: [S0141]
kind: lemma
title: minimality equals hereditary rigidity; closed under sub-web exchange
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0140]
related: [S0057]
proofs: [attacks/round25-exchange/03-compression.md]
referees: [attacks/round26-towers/05-referee-r25-03.md, attacks/round36-referee/referee-N61.md]
superseded_by:
tags: [exact, 2-adic, exchange]
statement_sha: 2faa354e3b3680f9
---

## Statement

A decomposition $t=\sum_{l\le M}b_ls_l$ is rank-attaining ($M=\chi(t)$) iff it is hereditarily rigid ([[S0140]]). If it is, then for every sub-web $W$ and every rank-attaining decomposition $w_W=\sum_{j\le|W|}\beta_jr_j$, the family $\{s_l\}_{l\notin W}\cup\{r_j\}_j$ with coefficients $(b|_{[M]\setminus W},\beta)$ is again a rank-attaining (hence independent, hereditarily rigid) decomposition of $t$, of depth $\max(e(b|_{[M]\setminus W}),e(\beta))$; and every sub-web with its coefficients is a rank-attaining decomposition of its own sum.

## Description

Lemma 1.2 of route 03. The proof is counting terms: a cheaper decomposition of a sub-sum would give fewer than $\chi(t)$ terms; the exchanged family has exactly $\chi(t)$ terms, so it is rank-attaining and independent, and coefficients are read blockwise. This is the formal basis of all exchange arguments: minimality is preserved by exchanging any sub-web for any rank-attaining decomposition of its sum, and depth is tracked blockwise.

## Evidence

`attacks/round25-exchange/03-compression.md` §1, Lemma 1.2.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §10: Correct (re-derived).

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 refereed Correct by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N61.md`): Correct. Replacing a sub-web counts terms; the exchanged family has $M$ terms, so it is rank-attaining and independent; depth is blockwise; heredity is the first clause applied to $w_W$. Re-derived with no extra hypothesis. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
