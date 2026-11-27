---
id: S33298
aliases: [S33298]
kind: conjecture
title: straddle law SL3 - some optimal decomposition of D^n_3 has a coordinate straddled by at most (1 - eps) chi(D^(n-1)_2) terms
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33286]
assumes: []
concludes: []
related: [S33292, S33299, S33300]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, structure, growth-law, open]
lean:
statement_sha: dd4c290bdf100ac2
---

## Statement

There are $\epsilon>0$ and $n_0$ such that for every $n\ge n_0$ there are a set $T$ of $\chi(D^n_3)$ stabilizer states with $\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ and a coordinate $i$ with $\beta_T(i)\le(1-\epsilon)\chi(D^{n-1}_2)$, where $\beta_T(i)$ is the number of $s\in T$ on whose support $x_i$ is not constant ([[S33286]]).

## Description

Equivalently, at least $|T|-(1-\epsilon)\chi(D^{n-1}_2)$ terms of the optimal decomposition are constant at $x_i$. It is the structural form of the increment law: it implies [[S33292]] by the straddle inequality [[S33286]](a) ([[S33299]]). Calibration: if the third layer were linear, then for at least half of the $n\le N$ every coordinate would be straddled by at least $\chi(D^{n-1}_2)-O(1)$ terms, so SL3 fails there. In a decomposition by bounded tiles, $\beta_T(i)$ is at most the number of terms of tiles through $i$, of order $n^2$. Whether that is below $(1-\epsilon)\chi(D^{n-1}_2)$ depends on the constants, so tilings do not decide SL3.

This is a statement about how one layer-3 decomposition distributes across its $n$ slices. No statement about single decompositions of $D^m_2$ in round 52 gives it (route file, Section 2).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Sections 1.4 and 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
