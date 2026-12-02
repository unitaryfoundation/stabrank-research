---
id: S42948
aliases: [S42948]
kind: theorem
title: reduction - SA_T (S41673) implies CAP_16 (S42941), with capture exponent 1
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: []
assumes: [S41673]
concludes: [S42941]
related: [S42940, S41812, S42942]
proofs: [attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent]
referees: [attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948]
superseded_by:
tags: [reduction, capture, T-state]
lean:
statement_sha: 52933490ac61f994
---

## Statement

If the answer to [[S41673]] is yes, then $f^*(d)\le d$ for every $d\ge1$, with $f^*$ as in [[S42940]]. In particular [[S42941]] holds with $A=1$.

## Description

SA_T says $\|P_WT^{\otimes n}\|^2\le F^n\dim W$ for every stabilizer span $W$, which is $f^*(d)\le d$; and $d\le d^{16}$. Proof: `attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`, Proposition R6.

## Evidence

Proof file, Proposition R6.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
- 2026-12-02 refereed: fresh-context referee, Correct with minor fixes; the fix is applied: [[S42940]] was moved from `uses` to `related`, since it supplies only the definition of $f^*$. Referee file `attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948`.
