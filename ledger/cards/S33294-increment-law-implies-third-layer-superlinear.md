---
id: S33294
aliases: [S33294]
kind: theorem
title: IL3 (S33292) implies chi(D^n_3) >= (eps/2) C(n-1,2) - O(1), hence S33281
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0311]
assumes: [S33292]
concludes: [S33281]
related: [S33295, S33296, S33297]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction]
lean:
statement_sha: e09c45317937af3d
---

## Statement

If [[S33292]] holds with constants $\epsilon,n_0$, then $\chi(D^n_3)\ge\frac\epsilon2\binom{n-1}2-\frac\epsilon2\binom{n_0-2}2$ for all $n\ge n_0$. In particular [[S33281]] holds.

## Description

Reduction card. Telescoping the increment law from $n_0$ gives $\chi(D^n_3)\ge\epsilon\sum_{m=n_0-1}^{n-1}\chi(D^m_2)$. Then $\chi(D^m_2)\ge\frac{m-1}2$ ([[S0311]]) and $\sum_{m=n_0-1}^{n-1}(m-1)=\binom{n-1}2-\binom{n_0-2}2$. So the third layer is quadratic using only the linear bound at the second layer: the exponent rises by one.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Sections 1.7 (Lemma 1.7.3) and 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
