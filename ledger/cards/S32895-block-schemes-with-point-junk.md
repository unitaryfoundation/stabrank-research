---
id: S32895
aliases: [S32895]
kind: proposition
title: block schemes with point junk - chi(psi_{3,c} + J) <= t with J supported on j strings gives gamma(3,cl) <= lt + ceil(lj/2), so lambda(3) <= (t + j/2)/c; and t >= gamma(3,c) - ceil(j/2)
status: deprecated
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0350]
related: [S0319, S0366, S32897]
proofs: [attacks/round52-first-rungs/04-adversary.md]
referees: []
superseded_by: S32980
tags: [W-state, upper-bound]
lean:
statement_sha: 98c953a7e9459dfc
---

## Statement

Let $c\ge1$, let $J$ be a vector on $3+c$ qubits supported on at most $j$ strings, and suppose $\chi(\psi_{3,c}+J)\le t$. Then $\gamma(3,cl)\le lt+\lceil lj/2\rceil$ for all $l\ge1$, hence $\lambda(3)\le(t+\frac j2)/c$. Conversely $t\ge\gamma(3,c)-\lceil j/2\rceil$.

## Description

The block decomposition of [[S0319]] is the case $(c,t,j)=(3,2,1)$ with $J=|111\rangle\otimes|f_B\rangle$, slope $\frac56$. Proof: place a copy on each of $l$ disjoint blocks of columns; the total junk is supported on at most $lj$ strings, and any two basis states span a two-point stabilizer state. The smallest instances that would lower $\lambda(3)\le\frac56$ ([[S0350]]): $\gamma(3,8)=6$ or $\gamma(3,9)=7$ (with $j=0$; $\gamma(3,7)\ge6$ by [[S0366]], so $b=7$ cannot help), or $(c,t,j)=(6,4,1)$, a five-term decomposition of $\psi_{3,6}$ with a single basis state as a term, giving $\lambda(3)\le\frac34$ ([[S32897]]).

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.5, Proposition 10.

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S32980 (referee).
