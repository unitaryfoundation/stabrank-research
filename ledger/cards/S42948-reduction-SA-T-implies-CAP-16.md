---
id: S42948
aliases: [S42948]
kind: theorem
title: reduction - SA_T (S41673) implies CAP_16 (S42941), with capture exponent 1
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S42940]
assumes: [S41673]
concludes: [S42941]
related: [S41812, S42942]
proofs: [attacks/auto-S41673-capture-exponent/01-capture-exponent.md]
referees: []
superseded_by:
tags: [reduction, capture, T-state]
lean:
statement_sha: 52933490ac61f994
---

## Statement

If the answer to [[S41673]] is yes, then $f^*(d)\le d$ for every $d\ge1$, with $f^*$ as in [[S42940]]. In particular [[S42941]] holds with $A=1$.

## Description

SA_T says $\|P_WT^{\otimes n}\|^2\le F^n\dim W$ for every stabilizer span $W$, which is $f^*(d)\le d$; and $d\le d^{16}$. Proof: `attacks/auto-S41673-capture-exponent/01-capture-exponent.md`, Proposition R6.

## Evidence

Proof file, Proposition R6.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
