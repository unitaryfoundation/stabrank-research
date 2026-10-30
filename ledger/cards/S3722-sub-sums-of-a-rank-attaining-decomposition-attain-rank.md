---
id: S3722
aliases: [S3722]
kind: lemma
title: every sub-sum of a rank-attaining decomposition attains its own rank, so no global phantom cluster exists
status: proved
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001]
assumes: []
concludes: []
related: [S3521, S0203]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: []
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
