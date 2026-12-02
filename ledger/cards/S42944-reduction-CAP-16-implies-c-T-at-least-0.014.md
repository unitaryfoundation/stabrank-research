---
id: S42944
aliases: [S42944]
kind: theorem
title: reduction - CAP_16 (S42941) implies chi(T^n) >= 2^(beta n/16) >= 2^(7n/500), settling S41810
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S42942]
assumes: [S42941]
concludes: [S41810]
related: [S42123, S41812]
proofs: [attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent]
referees: [attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948]
superseded_by:
tags: [reduction, capture, T-state]
lean:
statement_sha: 1a195ddb3b2c456f
---

## Statement

If [[S42941]] holds, then $\chi(|T\rangle^{\otimes n})\ge2^{\beta n/16}\ge2^{7n/500}$ for every integer $n\ge1$, where $\beta=\log_2(1/\cos^2(\pi/8))$. In particular [[S41810]] holds.

## Description

[[S42942]](4)-(5) give $a^*\le16$. Then [[S42942]](6) at $\delta=0$ gives $\chi(T^{\otimes n})^{16}\ge F^{-n}=2^{\beta n}$, and $\beta/16=0.0142779>0.014$. The same argument works for any degree below $\beta/0.014=16.3176$. It is the capture analogue of [[S42123]], whose hypothesis implies this one ([[S42946]]).

Proof: `attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`, Proposition R2.

## Evidence

Proof file, Proposition R2.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
- 2026-12-02 refereed: fresh-context referee, Correct; `attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948`. A reduction, not a settlement of [[S41810]]: one referee.
