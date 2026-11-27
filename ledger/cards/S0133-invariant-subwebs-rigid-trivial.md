---
id: S0133
aliases: [S0133]
kind: theorem
title: a Pauli leaving a sub-web of a rigid span invariant fixes every piece up to sign; projections see rigid spans only through sub-sum minimality
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0120, S0122, S0136, S0201, S4221]
related: [S0209, S0205, S0125]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N39.md]
superseded_by:
tags: [exact, rigid, projection, minimality]
statement_sha: 1a614f0a801e69ea
---

## Statement

Let $V$ be rigid ([[S0120]]) with basis $B$, $W\subseteq B$, and $P$ a Hermitian Pauli with $PV_W=V_W$. Then $P\in\pm S_s$ for every $s\in W$, so $\Pi_{\pm P}V_W=\mathrm{span}(W_\pm)$ with $W_\pm=\{s\in W:Ps=\pm s\}$ and $\Pi_{\pm P}\sum_Wb_ss=\sum_{W_\pm}b_ss$. Consequently no halving, twisting or doubling Pauli ([[S0201]]) leaves a sub-web of a rigid span invariant, and the projection exchange of [[S0203]] on a rigid rank-attaining span is exactly the sub-sum exchange ($W_\pm$ replaced by rank-attaining decompositions of $t_{W_\pm}$), with unchanged coefficients and no depth increase.

## Description

$P$ is a Clifford unitary preserving $V_W$, hence permuting its rays $\Sigma(V_W)=W$ (hereditary rigidity, [[S0136]]); a non-trivial orbit would be a Pauli pair, excluded by [[S0122]]. Answers Q 6.1 of round 25 route 06 ([[S0209]]) for rigid spans: invariant sub-webs exist but are trivially invariant, the lift recursion carries no projection information, and a rigid deep rank-attaining span (if [[S0134]] holds for the sieve tower) has depth invisible to termwise projections. The residual minimality constraint on a rigid deep web is additive splitting along every common signed Pauli, $\chi(t_W)=\chi(t_{W_+})+\chi(t_{W_-})$.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Thm 5.3, Cor 5.4, Prop 5.5.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N39.md`): Correct. $P$ permutes $\Sigma(V_W)=W$; a nontrivial orbit is a Pauli pair, excluded; the rest follows termwise. |
- 2026-10-31 Edge S0203 re-pointed to S4221: only the exchange clause is used, and images in a rigid span are the pieces or 0; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
