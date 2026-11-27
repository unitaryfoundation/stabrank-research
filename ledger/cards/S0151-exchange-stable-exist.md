---
id: S0151
aliases: [S0151]
kind: theorem
title: exchange-stable decompositions exist and attain e_min of every sub-sum and the lattice depth of their span
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0140, S0141, S0150]
related: [S0057, S4180]
proofs: [attacks/round25-exchange/03-compression.md]
referees: [attacks/round26-towers/05-referee-r25-03.md, attacks/round36-referee/referee-N61.md]
superseded_by:
tags: [exact, 2-adic, exchange]
statement_sha: d4755eaab480c26a
---

## Statement

Every $t$ with $\chi(t)=M$ has an exchange-stable rank-attaining decomposition ([[S0150]]); any $B$ with $\vec e(B)$ lexicographically minimal is one. For an exchange-stable $B$ with span $V$: $e(b)=e^{\min}(t)=e^{\min}(V,t)$; $e(b|_W)=e^{\min}(w_W)$ for every sub-web $W$; and every sub-web with its coefficients is an exchange-stable rank-attaining decomposition of its sum.

## Description

Thm 3.2 of route 03. Depths of rank-attaining decompositions are bounded by $M\log_2M$ (Cramer and Hadamard, [[S0103]]), so a lex-minimal $B$ exists; an improving exchange of a sub-web $W$ ([[S0141]]) would leave the entries above $e(b|_W)$ unchanged and remove at least one entry equal to it, giving a lex-smaller vector. Re-basing inside $V$ ([[S0101]]) is itself an exchange, so the lattice depth is attained. Consequence: $e^{\min}$ is realised by a decomposition in which minimality has been exhausted sub-web by sub-web, and all of route 01's lattice theory applies to it.

## Evidence

`attacks/round25-exchange/03-compression.md` §3.1, Thm 3.2.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §1: Correct. Cosmetic: existence of a lex-minimal depth vector follows from finiteness of the set of stabilizer rays (the M log M Cramer bound is unnecessary and applies only to integral targets); valuations require $t\in\mathbb Q(i)^{2^n}$, automatic for integral $t$ and for sub-sums. S0101/S0103 are not needed by the proof.

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 refereed Correct by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md).
- 2026-10-30 Edge S0103 dropped: finiteness of stabilizer rays gives the lex-minimal basis, as the round 26 referee recorded; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N61.md`): Minor. The existence step cites a Cramer bound that needs integral $t$ and unlisted S0103; finiteness of stabilizer rays repairs it. Read $t\in\mathbb Q(i)^{2^n}$. All other clauses follow from the definitions and S0141. |
- 2026-10-31 Per attacks/round36-referee/referee-N61.md, S0101 is never needed, since clause (4) is an exchange of $W=[M]$ with no lattice input.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
