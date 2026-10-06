---
id: S0334
aliases: [S0334]
kind: theorem
title: c*_k <= min_s 4 * 3^((s-3)/4) / C(s,k) = 2^(-1.6617 k + O(log k))
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309, S0362]
related: [S0310]
proofs: [writeup/series/02e_spanning_beyond_13.tex]
referees: []
superseded_by:
tags: [Dicke, layer-constant, upper-bound]
statement_sha: 9af94579929965b2
---

## Statement

With $\vartheta=-\log_2(3^{1/4}-1)=1.66167\ldots$: $c^*_k\le\min_{s\ge k}4\times3^{(s-3)/4}/\binom sk=2^{-\vartheta k+O(\log k)}$, and the decay rate $\rho=\lim_k(-\log_2c^*_k)/k$ of [[S0313]] satisfies $\rho\ge\vartheta$.

## Description

Note 2e, Corollary 6: the complete layer $K^{(k)}_s$ is a tile of rank at most $S(s)\le4\times3^{(s-3)/4}$ ([[S0331]]); optimize $s$. Supersedes the exponents $1.2716$ ([[S0310]]) and $1.4774$ (Note 2d, Corollary 3).

## Evidence

`writeup/series/02e_spanning_beyond_13.tex` (Corollary 6); constants to fifty digits in `attacks/dicke-program/proofs/spanning_vetting/exponent_constants.py`.

## History

- 2026-10-02 card created from Note 2e of the Dicke series.
- 2026-10-03 `uses` re-pointed from the deprecated [[S0331]] to [[S0362]].
