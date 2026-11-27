---
id: S3722
aliases: [S3722]
kind: lemma
title: every sub-sum of a rank-attaining decomposition attains its own rank, so no global phantom cluster exists
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001]
assumes: []
concludes: []
related: [S3521, S0203]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round37-referee/referee-R11.md]
superseded_by:
tags: [phantom-clusters, stabilizer-rank, round35]
lean:
statement_sha: d4e9948e730ee48c
---

## Statement

If $t=\sum_{l=1}^Mc_ls_l$ with $s_l$ stabilizer states and $M=\chi(t)$, then $\chi\big(\sum_{l\in P}c_ls_l\big)=|P|$ for every non-empty $P\subseteq[M]$. In particular $\sum_{l\in P}c_ls_l\ne0$.

## Description

Successor of clause (1) of [[S3521]], which is true. The proof is subadditivity of $\chi$: a shorter decomposition of the sub-sum, with the terms outside $P$, would decompose $t$ with fewer than $M$ states. [[S0203]], cited by the root, concerns Pauli-invariant sub-webs and is not needed. The root's second sentence, that a linearly independent family has no vanishing sub-sum, is the definition of independence when all $c_l\ne0$, and is not carded.

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 2.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R11.md`): Correct. Subadditivity: a shorter decomposition of the sub-sum plus the terms outside $P$ beats $M$. The "in particular" follows from $\chi(0)=0$, or directly by dropping $P$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
