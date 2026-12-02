---
id: S42213
aliases: [S42213]
kind: theorem
title: reduction - Conjecture DD (S42202) implies Conjecture DD-qp (S42207)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-dd-witnesses
uses: [S42200]
assumes: [S42202]
concludes: [S42207]
related: [S42203, S42208]
proofs: [attacks/auto-S42202-dd-witnesses/01-witnesses.md]
referees: [attacks/auto-S42202-dd-witnesses/02-referee-A.md, attacks/auto-S42202-dd-witnesses/03-referee-B.md]
superseded_by:
tags: [reduction, T-state, approximate-rank, polynomial-method]
lean:
statement_sha: d8665c213c40ce94
---

## Statement

If Conjecture DD ([[S42202]]) holds with constants $C,\epsilon,\ell$, then Conjecture DD-qp ([[S42207]]) holds with $\gamma=2+\epsilon$ and any $c,C'>0$ with $c+C'/2<\epsilon(4+\epsilon)/(8\ln15)$.

## Description

Proof (`01-witnesses.md`, 1.2). DD forces $C\ge2+\epsilon$ (otherwise $d=0$, outside [[S42200]]), so for large $m$, $k=\lceil m^C\rceil$ and $d=\lfloor k/m^{2+\epsilon}\rfloor$ satisfy $k>d\ge1$ and $k/d\ge m^{2+\epsilon}$; $k\le e^{C'(\ln m)^2}$ and $m^{-\ell}\ge e^{-c(\ln m)^2}$ for large $m$, for any $c,C'>0$; the threshold is positive. Together with [[S42208]] this re-derives [[S42203]]; the card puts the chain S42202 -> S42207 -> S41800 in the graph.

## Evidence

`attacks/auto-S42202-dd-witnesses/02-referee-A.md` and `03-referee-B.md`, sections S42207.

## History

- 2026-12-02 created by agent E (pull request 24), on referee A's suggestion; the implication was checked by both referees as part of S42207's Description before this card existed.
