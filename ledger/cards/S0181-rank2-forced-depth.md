---
id: S0181
aliases: [S0181]
kind: theorem
title: rank 2 forced depth: e_min is 0 or 2 for unit-supported targets, and 2 when the support is 4 times any flat in it
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0110, S0180]
related: [S0109, S0105, S0057]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, rank-2, lower-bound]
statement_sha: 850121e70490f603
---

## Statement

Let $t$ be unit-supported ($|t|=1$ on its support $S$), $S$ not a flat, $\chi(t)=2$. Then $e^{\min}(t)\in\{0,2\}$; $e^{\min}(t)=0$ iff $t$ has a rank-2 decomposition with two distinct flats (types (N) or (X) of [[S0180]]); and $e^{\min}(t)=2$ whenever $|S|\ge2^{m(S)+2}$, where $m(S)$ is the largest dimension of a flat contained in $S$. Conversely, for every non-flat $S$ with $\deg\mathbf 1_S=2$ on $\mathrm{aff}(S)$ and every Clifford phase $\tau_0$ on $\mathrm{aff}(S)$, $\chi(\tau_0\mathbf 1_S)=2$.

## Description

First examples of integral targets all of whose rank-attaining decompositions are deep: $e^{\min}(t)$ is forced positive by a counting argument (support versus flats inside it), not by rigidity of a particular span. Applies to $\mathbf 1_{\{|x|\equiv1\ (4)\}}$ for $n\ge7$ ([[S0182]]) and to $D^6_3$ (route file Prop 5.1). This is the rank-2 shadow of the capture phenomenon: a target much larger than any flat it contains cannot be reached at depth $0$ by its own rank. The proof is [[S0180]] plus the fact that $e^{\min}(t)$ is the minimum of the depth over all rank-2 decompositions.

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` Theorem 1.3.

## History

- 2026-10-02 created in round 25 by agent 05.
