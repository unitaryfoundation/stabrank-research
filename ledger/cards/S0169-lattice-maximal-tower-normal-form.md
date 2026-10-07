---
id: S0169
aliases: [S0169]
kind: theorem
title: in a lattice-maximal rank-attaining basis the depth is a nested chain of lattice gaps with rank-attaining non-stabilizer carries
status: refereed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0101, S0103, S0164, S0165]
related: [S0107, S0106]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md]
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
