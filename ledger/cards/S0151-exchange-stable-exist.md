---
id: S0151
aliases: [S0151]
kind: theorem
title: exchange-stable decompositions exist and attain e_min of every sub-sum and the lattice depth of their span
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0101, S0103, S0140, S0141, S0150]
related: [S0057]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange]
statement_sha: d4755eaab480c26a
---

## Statement

Every $t$ with $\chi(t)=M$ has an exchange-stable rank-attaining decomposition ([[S0150]]); any $B$ with $\vec e(B)$ lexicographically minimal is one. For an exchange-stable $B$ with span $V$: $e(b)=e^{\min}(t)=e^{\min}(V,t)$; $e(b|_W)=e^{\min}(w_W)$ for every sub-web $W$; and every sub-web with its coefficients is an exchange-stable rank-attaining decomposition of its sum.

## Description

Thm 3.2 of route 03. Depths of rank-attaining decompositions are bounded by $M\log_2M$ (Cramer and Hadamard, [[S0103]]), so a lex-minimal $B$ exists; an improving exchange of a sub-web $W$ ([[S0141]]) would leave the entries above $e(b|_W)$ unchanged and remove at least one entry equal to it, giving a lex-smaller vector. Re-basing inside $V$ ([[S0101]]) is itself an exchange, so the lattice depth is attained. Consequence: $e^{\min}$ is realised by a decomposition in which minimality has been exhausted sub-web by sub-web, and all of route 01's lattice theory applies to it.

## Evidence

`attacks/round25-exchange/03-compression.md` §3.1, Thm 3.2.

## History

- 2026-10-02 created and proved in round 25 by agent 03.
