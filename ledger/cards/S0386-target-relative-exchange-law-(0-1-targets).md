---
id: S0386
aliases: [S0386]
kind: question
title: target-relative exchange law (0/1 targets)
status: stated
priority: parked
date: 2026-10-05
round: attacks/round26-towers
uses: [S0112]
related: [S0045, S0106, S0134, S0182, S0381]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open, target-relative]
statement_sha: 29d011a4363c3715
---

## Statement

Let $A_{01}(M) = \sup \{e^{\min}(t) : t \in \{0,1\}^{2^n}, \chi(t)=M\}$. Is $A_{01}(M) \le C M^\theta$ for some $\theta < 3/10$? Is $A_{01}(M) = A(M)$?

## Description

If $A_{01}(M) < A(M)$, the 0/1 constraint is a genuine lever for S0112. If $A_{01}(M) = A(M)$, the exchange route is as hard as bounding A(M) uniformly.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §5, Question 5.1. Known: $A_{01}(2)=2=A(2)$ ([[S0182]]).

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-06 coordinator review (round 26 close): proofs pointer removed from a question card; related and tags filled in.
- 2026-10-06 claimed by round 28 route 03 (attacks/round28-amax/00-brief.md)
- 2026-10-07 round 28 closed: definition card S0585 for $A_{01}(M)$; $A_{01}(M)=A(M)$ for $M\le3$ (S0584, S0589); first possible gap at $M=4$, decided by S0588; the first question implies S0112 (reduction S0587). Both questions open, back to `stated`.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
