---
id: S0209
aliases: [S0209]
kind: question
title: do rank-attaining decompositions always have a Pauli-invariant sub-web containing a deepest piece?
status: claimed
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0200, S0203]
related: [S0057, S0056, S0205, S0207]
proofs: []
referees: []
superseded_by:
tags: [exact, exchange, open, 2-adic]
statement_sha: 257b44d225bfad04
---

## Statement

Let $t=\sum_{l\le M}b_ls_l$ be a rank-attaining decomposition of an integral $t$ with $M\ge2$ and depth $e>0$. Is there a non-identity Pauli $P$ and a sub-web $W$ with $|W|\ge2$, $PV_W=V_W$, containing a piece of valuation $-e$? If this holds hereditarily (for every rank-attaining decomposition of every projected target), does the recursion of [[S0203]] give $e^{\min}(t)\le2\cdot(\text{number of non-}Z\text{-type lift steps})$?

## Description

The crux of route 06: exchange through a projection ([[S0203]]) needs an invariant sub-web; rigid spans (route 02) have none, since Pauli-related pairs span six stabilizer rays ([[S0205]]). A negative answer (a rigid deep rank-attaining span) would show $e^{\min}$ is not controlled by lifts; a positive hereditary answer would give a depth recursion for optimal decompositions, which is the content of Conj 10.7a ([[S0056]]).

## Evidence

`attacks/round25-exchange/06-projections.md` Q 6.1.

## History

- 2026-10-02 created in round 25 by agent 06.
- 2026-10-05 claimed by round 26 route 03 (`attacks/round26-towers/00-brief.md`).
