---
id: S33895
aliases: [S33895]
kind: theorem
title: reduction - HW_2 at layer 2 implies HW at layer 3 (weak form to weak form, strong to strong)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33892]
assumes: [S33894]
concludes: [S33565]
related: [S33893]
proofs: [attacks/round52-first-rungs/42-junk-charge-third-layer.md]
referees: [attacks/round52-first-rungs/50-referee-42.md]
superseded_by:
tags: [Dicke, restricted-class, reduction]
lean:
statement_sha: 6cb2ebe164a2c327
---

## Statement

If [[S33894]] holds in its strong form, then [[S33565]] holds; if [[S33894]] holds in its weak form, then $h_3(n)-n\to\infty$, with $h_k$ as in [[S33892]].

## Description

Immediate from the class slicing inequality $h_3(n)\ge h_2(n-1)$ ([[S33892]](1)): a strong bound $h_2(m)\ge m^{1+\epsilon}$ gives $h_3(n)\ge(n-1)^{1+\epsilon}\ge n^{1+\epsilon/2}$ for large $n$, and $h_2(m)-m\to\infty$ gives $h_3(n)-n\ge h_2(n-1)-(n-1)-1\to\infty$. The converse is not known.

## Evidence

`attacks/round52-first-rungs/42-junk-charge-third-layer.md`, Section 1.4.

## History

- 2026-11-22 created in round 52 by line 42.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/50-referee-42.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
