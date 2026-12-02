---
id: S42943
aliases: [S42943]
kind: theorem
title: reduction - CAP_poly (S42940) implies TE (S41583), with B = 2 and c' = beta/(2C)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-capture-exponent
uses: [S42942]
assumes: [S42940]
concludes: [S41583]
related: [S41584, S41800, S42121]
proofs: [attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent]
referees: [attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948]
superseded_by:
tags: [reduction, capture, approximate-rank, T-state]
lean:
statement_sha: 6b326a848e795934
---

## Statement

If [[S42940]] holds with constants $A$ and $C$, then $\chi_{2^{-2m}}(T^{\otimes m})\ge2^{\beta m/(2C)}$ for every $m\ge1$, where $\beta=\log_2(1/\cos^2(\pi/8))$. So [[S41583]] holds with $B=2$ and $c'=\beta/(2C)$.

## Description

[[S42942]](4)-(5) give $C\ge1$ and $a^*\le C$. Then [[S42942]](6) at $\delta=2^{-2m}$ gives $\chi^C\ge\frac{15}{16}2^{\beta m}$, and $\beta/2>\log_2(16/15)$ absorbs the constant for every $m\ge1$. With the refereed [[S41584]] this gives [[S41800]]. Directly, (6) gives exponential approximate rank $(1-\delta^2)^{1/C}2^{\beta m/C}$ at every fixed $\delta<1$. This is the capture analogue of [[S42121]].

Proof: `attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`, Proposition R1.

## Evidence

Proof file, Proposition R1.

## History

- 2026-12-02 created by agent D (claim PR #89, ids S42940-S42979).
- 2026-12-02 refereed: fresh-context referee, Correct; `attacks/auto-S41673-capture-exponent/referees.md#02-referee-s42942-s42948`.
