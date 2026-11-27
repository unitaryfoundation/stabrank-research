---
id: S34440
aliases: [S34440]
kind: theorem
title: reduction - the two-kill statement TK implies Q5 (tau_3(l) >= tau_3(l-3) + 5 for all l >= 3)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34430, S34433]
assumes: [S34438]
concludes: [S34437]
related: [S34435, S34439]
proofs: [attacks/round52-first-rungs/58-tau-growth.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, reduction, kill-count]
lean:
statement_sha: 228fa420474d933f
---

## Statement

If [[S34438]] holds, then [[S34437]] holds.

## Description

Fix $\ell\ge3$. If $\tau_3(\ell)=\tau_3(\ell-1)+2$, then $\tau_3(\ell)-\tau_3(\ell-3)=2+\Delta_{\ell-1}+\Delta_{\ell-2}\ge5$, since two consecutive increments sum to at least $3$ ([[S34433]]). If $\tau_3(\ell)=\tau_3(\ell-1)+1$, then $\epsilon(\ell)=\epsilon(\ell-1)$, and [[S34430]] rules out alternative (i) of TK. Alternative (ii) and [[S34430]] give $\epsilon(\ell)\ge\epsilon(\ell-3)+2$, which is $\tau_3(\ell)\ge\tau_3(\ell-3)+5$.

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Reduction 58.9(a).

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
