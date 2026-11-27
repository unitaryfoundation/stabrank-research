---
id: S33036
aliases: [S33036]
kind: theorem
title: reduction - basis-free W-stability WS (S33037) implies lambda(3) >= 1/2 + min(eps, beta / 31.2) (R1, S32804)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0030, S0326, S0350, S0373, S32800, S32801, S32802]
assumes: [S33037]
concludes: [S32804]
related: [S33030, S32869, S32870, S32940]
proofs: [attacks/round52-first-rungs/10-reduction-and-pure-case.md]
referees: [attacks/round52-first-rungs/19-referee-10.md]
superseded_by:
tags: [W-state, lower-bound, reduction, stability]
lean:
statement_sha: aa83f94fe47febe4
---

## Statement

If [[S33037]] holds with constants $\epsilon,\beta,m_0$, then $\gamma(3,b)\ge(\frac12+\min(\epsilon,\frac\beta{31.2}))b$ for every $b\ge m_0$; in particular $\lambda(3)>\frac12$ ([[S32804]]).

## Description

Theorem R-WS of the route file (Section 2.4). Take an optimal $T$ with at most $(\frac12+\epsilon)b$ terms, its slice set $S$ at $e_1$, and the Lagrangian $\mathcal M$ given by [[S33037]]. A Clifford $U$ on $R$ taking $\mathcal M$ to the $Z$-type Paulis turns $T$ into a decomposition of $W_3\otimes UW_b$ ($\chi=\lceil b/2\rceil$) whose slices at $e_1$ have support dimension $\dim_{\mathcal M}v$. Terms of Schmidt rank at most $2$ carry charge at most $1$ each and number at most $11.2e$ ([[S32800]]); Schmidt-rank-4 terms carry at most $12e+8e$ ([[S32802]] (i), (ii) in the rotated basis, with [[S32801]]). So $\beta b\le31.2e$. Since [[S32869]] implies [[S33037]], this contains [[S33030]] up to the constant. For pure decompositions any of the $56$ contracted rows may replace the row $e_1$. The bounded-excess analogue of [[S33037]] gives $\gamma(3,b)-\frac b2\to\infty$ the same way.

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Section 2.4.

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/19-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
