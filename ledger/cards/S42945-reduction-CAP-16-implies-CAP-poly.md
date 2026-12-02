---
id: S42945
aliases: [S42945]
kind: theorem
title: reduction - CAP_16 (S42941) implies CAP_poly (S42940)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: []
assumes: [S42941]
concludes: [S42940]
related: [S42943, S42944]
proofs: [attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent]
referees: [attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948]
superseded_by:
tags: [reduction, capture, T-state]
lean:
statement_sha: 854660578c022f65
---

## Statement

If [[S42941]] holds with constant $A$, then [[S42940]] holds with constants $A$ and $C=16$.

## Description

Immediate: CAP_16 is the case $C=16$ of CAP_poly. Carded so that the chain CAP_16 to TE ([[S42943]]) to [[S41800]] is visible. Proof: `attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`, Proposition R3.

## Evidence

Proof file, Proposition R3.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
- 2026-12-02 refereed: fresh-context referee, Correct; `attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948`.
