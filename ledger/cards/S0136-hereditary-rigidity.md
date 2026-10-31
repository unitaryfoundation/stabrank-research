---
id: S0136
aliases: [S0136]
kind: lemma
title: hereditary rigidity: sub-spans of a rigid span are rigid, have dominated exponents, and contain no Pauli pair
status: refereed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100, S0101, S0120, S0122, S0205]
related: [S0123, S0133]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N36.md]
superseded_by:
tags: [exact, rigid, structure]
statement_sha: 221ce3d4f7361213
---

## Statement

If $V$ is rigid ([[S0120]]) with basis $B$, then for every $W\subseteq B$ the span $V_W$ is rigid with $\Sigma(V_W)=W$ and $a_{\max}(V_W)\le a_{\max}(V)$; no two elements of $B$ are Pauli-related ($s'\propto Ps$), no two have stabilizer distance $k\in\{1,2\}$ with nonzero overlap, and no ray $u\in\Sigma(V)$ has $Pu\in V$ for a Pauli $P\notin\pm S_u$.

## Description

A stabilizer state of $V_W\subseteq V$ is a multiple of some $s\in B$, and $s\in V_W$ forces $s\in W$ by independence; the exponent inequality is round 25 route 01 Cor 1.3 ([[S0101]]). The Pauli statements follow because $\mathrm{span}(u,Pu)$ is a logical qubit with six rays ([[S0205]]) that would be a sub-span spanned by two rays of $V$. Used throughout route 02: in the Schmidt argument for tensor products ([[S0123]]) and for invariant sub-webs ([[S0133]]).

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Lemmas 1.3, 1.4.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`); S0122 moved from `related` to `uses` since the $k\in\{1,2\}$ clause is its ray count applied to the rigid pair span.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N36.md`): Correct. Every clause follows from independence, S0101's sub-basis embedding, and the ray counts of S0122 and S0205. |
