---
id: S0209
aliases: [S0209]
kind: question
title: do rank-attaining decompositions always have a Pauli-invariant sub-web containing a deepest piece?
status: deprecated
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0200, S0203]
related: [S0057, S0056, S0205, S0207, S0400, S0402, S0405]
proofs: [attacks/round26-towers/03-invariant-subwebs.md]
referees: []
superseded_by: S0402
tags: [exact, exchange, open, 2-adic]
statement_sha: 257b44d225bfad04
---

## Statement

Let $t=\sum_{l\le M}b_ls_l$ be a rank-attaining decomposition of an integral $t$ with $M\ge2$ and depth $e>0$. Is there a non-identity Pauli $P$ and a sub-web $W$ with $|W|\ge2$, $PV_W=V_W$, containing a piece of valuation $-e$? If this holds hereditarily (for every rank-attaining decomposition of every projected target), does the recursion of [[S0203]] give $e^{\min}(t)\le2\cdot(\text{number of non-}Z\text{-type lift steps})$?

## Description

The crux of route 06: exchange through a projection ([[S0203]]) needs an invariant sub-web; rigid spans (route 02) have none, since Pauli-related pairs span six stabilizer rays ([[S0205]]). A negative answer (a rigid deep rank-attaining span) would show $e^{\min}$ is not controlled by lifts; a positive hereditary answer would give a depth recursion for optimal decompositions, which is the content of Conj 10.7a ([[S0056]]).

## Evidence

`attacks/round25-exchange/06-projections.md` Q 6.1.

Answered 2026-10-05 (round 26 route 03, `attacks/round26-towers/03-invariant-subwebs.md`). **First clause: no.** Counterexample ([[S0402]]): $t=\mathbf 1_{\{x_1x_2+x_3x_4+x_5x_6=0\}}$ on 6 qubits, $\chi(t)=2$, $e^{\min}(t)=2$; every rank-attaining decomposition is a full-support pair with ratio $\pm(-1)^q$ (depth 2), and no non-identity Pauli preserves its span. It fails for every rank-attaining decomposition, so the minimal-depth and "after exchange" forms fail too. Where the first clause holds it is often trivial: for any target with a Pauli symmetry (including $\mathbf 1_{\Lambda_5}$, via $Z^{\otimes n}$) every sub-web is invariant and [[S0203]] gives nothing ([[S0400]]). **Second clause: yes, in whole-web form** ([[S0405]]): for split trees, $e^{\min}(t)\le2N(t)$, with path length at most $n$; for proper sub-webs the clause has no content. The sieve target splits iff $4\mid n$ ([[S0404]]); the layer has no $Z$-only split tree ([[S0406]]); the target-relative non-trivial form for the layer is [[S0407]].

## History

- 2026-10-02 created in round 25 by agent 06.
- 2026-10-05 claimed by round 26 route 03 (`attacks/round26-towers/00-brief.md`).
- 2026-10-05 answered by S0402 (first clause refuted) and S0405 (second clause, whole-web form), round 26 route 03; status set to refuted.
- 2026-10-06 coordinator review (round 26 close): status changed from `refuted` to `deprecated`, `superseded_by: S0402`, following the round-26 brief's convention for answered questions (as for S0187 -> S0421).
