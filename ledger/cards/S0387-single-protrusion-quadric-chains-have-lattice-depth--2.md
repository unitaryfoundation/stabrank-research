---
id: S0387
aliases: [S0387]
kind: theorem
title: single-protrusion quadric chains have lattice depth <= 2
status: proved
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0101]
related: [S0147, S0385, S0388, S0172]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, quadric-chain]
statement_sha: 2991c30d3c7d01c2
---

## Statement

If a quadric chain has at every level a single stabilizer state protrusion, it resolves to a stabilizer state, and $e^{\min}(V, t+w) \le 2$ for every $w \in L_S(V)$.

## Description

The depth of a single-protrusion quadric chain is 'fake' since the protrusion is in V. See Prop 4.4 in route 02.

## Evidence

`attacks/round26-towers/02-tall-towers.md` Prop 4.4 and Example 4.3 ($L=2$: computed $e^{\min}(V,t)=a_{\max}(V)=2$, `attacks/round26-towers/data/r26_02_quadric_chain.log`).

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-06 coordinator review (round 26 close): dependencies, related and tags filled in.
