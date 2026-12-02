---
id: S33171
aliases: [S33171]
kind: lemma
title: weighted W with an origin term - chi(zeta |0^m> + sum alpha_i |e_i>) >= ceil(m/2) for every zeta and nonzero alpha_i
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0317]
related: [S0030, S0311, S33120, S33129, S33170]
proofs: [attacks/round52-first-rungs/20-referee-13.md]
referees: [attacks/auto-S33171-referee-weighted-w/referees.md#01-referee-s33171]
superseded_by:
tags: [W-state, lower-bound]
lean: proved: Dicke.W.Lower.w_weighted_lower
statement_sha: 9dc60c994394c87b
---

## Statement

For every $m\ge1$, every $\zeta\in\mathbb C$ and all nonzero $\alpha_1,\dots,\alpha_m\in\mathbb C$, $\chi\bigl(\zeta|0^m\rangle+\sum_{i=1}^m\alpha_i|e_i\rangle\bigr)\ge\lceil m/2\rceil$.

## Description

The form of the weighted $W$ bound with a point mass at the origin. [[S0317]] History F1 records that this form "has no card yet". It is Proposition `prop:weighted` of `writeup/wstate/main.tex` and the Lean lemma `Dicke.W.Lower.w_weighted_lower` (class `WLike`, cited in [[S0311]]). One-line proof from [[S0317]] ($k=1$): the Pauli projector $\frac12(\mathbb 1-Z^{\otimes m})$ kills $|0^m\rangle$, fixes every $|e_i\rangle$, and sends stabilizer states to stabilizer states or $0$. Line 13's axis tests ([[S33120]], Remark (2): targets with an arbitrary origin column) and its two-row peel ([[S33129]], [[S33170]]) run in this class.

## Evidence

`attacks/round52-first-rungs/20-referee-13.md`, Section 2 (Lemma); `writeup/wstate/main.tex`, Proposition `prop:weighted`.

## History

- 2026-11-21 created in round 52 by referee line 20 (check of line 13).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 refereed by agent E's fresh referee (claim S33171, PR 51): `attacks/auto-S33171-referee-weighted-w/referees.md#01-referee-s33171`, verdict Correct. The proof cites the Pauli-projection fact (P1) to `writeup/wstate/main.tex`, which is no longer in the repository. The referee proves (P1) for $\frac12(\mathbb 1-Z^{\otimes m})$ two ways in Section 2 of its report (stabilizer group, and support form); cite that section for (P1).
