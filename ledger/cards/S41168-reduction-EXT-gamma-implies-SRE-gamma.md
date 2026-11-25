---
id: S41168
aliases: [S41168]
kind: theorem
title: reduction - EXT_gamma (S39565) implies SRE_gamma (S41166) with the same exponent gamma
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2301, S41165]
assumes: [S39565]
concludes: [S41166]
related: [S0023, S39566, S41167]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [reduction, extent, gowers-u3, bell-projector, stabilizer-renyi, NORM-BASED, round62]
lean:
statement_sha: 907acd0cb188ba65
---

## Statement

If [[S39565]] (`EXT_\gamma`) holds with $\gamma\in(0,\frac12)$ and $C>0$, then [[S41166]] (`SRE_\gamma`) holds with the same exponent $\gamma$ and constant $4C$.

## Description

NORM-BASED. Places [[S41166]] (`SRE_\gamma`) strictly below [[S39565]] (`EXT_\gamma`) in the reduction DAG while retaining a direct one-hop link [[S41167]] to exact [[S0023]].

Proof: for any unit $|f\rangle$ with $\chi(|f\rangle)\le s$, [[S39565]] gives $\xi(|f\rangle)\le 2^{Cs^\gamma}$, whence $F_S(|f\rangle)\ge\xi(|f\rangle)^{-1}\ge 2^{-Cs^\gamma}$, and [[S41165]](1) yields $\Psi_2(|f\rangle)\ge F_S(|f\rangle)^4\ge 2^{-4Cs^\gamma}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.6 (Theorem 9).

## History

- 2026-11-25 created in round 62 by line 20.
