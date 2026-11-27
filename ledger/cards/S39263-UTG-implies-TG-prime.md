---
id: S39263
aliases: [S39263]
kind: theorem
title: UTG implies TG' with the same constants
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S39261]
concludes: [S38190]
related: [S38191, S39264, S0023]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md]
referees: [attacks/round59-bk-star/20-referee-18.md]
superseded_by:
tags: [W-tower, uniformity, reduction]
lean:
statement_sha: bcb1911ef99004cd
---

## Statement

If the inequality of [[S39261]] holds with constants $(\delta,\epsilon,m_0)$, then the inequality of [[S38190]] holds with the same constants $(\delta,\epsilon,m_0)$.

## Description

Take $\Psi=W_m^{\otimes j}$.
- If $\chi(W_m^{\otimes j})<m^{2+\epsilon}$, UTG is the TG$'$ inequality.
- Otherwise contract the new block with $\langle e_1|$, which gives $\chi(W_m^{\otimes(j+1)})\ge\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$.

The $j$-range of TG$'$ plays no role. With [[S38191]], UTG implies [[S0023]]. [[S39264]] reaches the same conclusion through $T$-powers, without the tower.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.1 (F1).

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/20-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
