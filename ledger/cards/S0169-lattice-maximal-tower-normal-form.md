---
id: S0169
aliases: [S0169]
kind: theorem
title: in a lattice-maximal rank-attaining basis the depth is a nested chain of lattice gaps with rank-attaining non-stabilizer carries
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0101, S0164, S4180, S4212]
related: [S0107, S0106]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md, attacks/round36-referee/referee-N62.md]
superseded_by:
tags: [exact, 2-adic, exchange, lattice]
statement_sha: 7912a20093bf269f
---

## Statement

Let $B$ be a lattice-maximal stabilizer basis ([[S0101]]) of a rank-attaining span $V$ of an integral $t$, with depth $e=e^{\min}(V,t)$, classes $W_j$ and carries $c_j$ ([[S0164]]). Then for every $j<e$: $W_j$ is lattice-maximal for $V_{W_j}$, $e^{\min}(V_{W_j},c_j)=j+1\le a_{\max}(V_{W_j})$, and $\chi(c_j)=|W_j|$. Hence a rank-attaining decomposition of depth $e$ contains a nested chain $V_{W_0}\subseteq\dots\subseteq V_{W_{e-1}}$ of spans with lattice exponents $a_{\max}(V_{W_j})\ge j+1$, each carrying an integral vector $c_j$ of exchange depth exactly $j+1$ for which $W_j$ is rank-attaining; no carry with $|W_j|\ge2$ is a stabilizer state and no carry lies in $L_S(V_{W_j})$.

## Description

Combines route 01's hereditary lattice-maximality with the carry recursion: after exchange is exhausted, depth is the length of a nested chain of lattice gaps whose generators are rank-attaining non-stabilizer vectors. The chain's carries are flats (excluded); the sieve pair's carry is not. A super-logarithmic depth needs such a chain with $|W_{e-1}|$ small relative to $2^{e/2}$ ([[S0171]], [[S0172]]).

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 3.7.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 refereed Correct, round 28 route 05.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $e^{\min}\le a_{\max}$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N62.md`): Correct. Every clause follows from S0101 (heredity), S4180 and S0165(2); integrality is sealed here. "Hence" must be read for this $B$, or for depth $e^{\min}(V,t)$ inside $V$. |
- 2026-10-31 Edge S0165 re-pointed to S4212: only part (2) is used, unchanged; see attacks/round36-referee/Y5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
