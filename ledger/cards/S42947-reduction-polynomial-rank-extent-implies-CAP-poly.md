---
id: S42947
aliases: [S42947]
kind: theorem
title: reduction - polynomial rank-extent (S42120) implies CAP_poly (S42940)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S42946]
assumes: [S42120]
concludes: [S42940]
related: [S42121, S42943]
proofs: [attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent]
referees: [attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948]
superseded_by:
tags: [reduction, capture, extent, rank-extent, T-state]
lean:
statement_sha: 6652f9337488fd8a
---

## Statement

If the answer to [[S42120]] is yes, with $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k\ge1$, then [[S42940]] holds with the same $A$ and $C$.

## Description

By the first sentence of [[S42946]], $f^*(d)\le\mathcal S_{\rm opt}(d)\le Ad^C$. Proof: `attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`, Proposition R5.

## Evidence

Proof file, Proposition R5.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
- 2026-12-02 refereed: fresh-context referee, Correct; `attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948`.
