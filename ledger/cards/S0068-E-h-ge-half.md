---
id: S0068
aliases: [S0068]
kind: theorem
title: E(h) >= h/2 + 1
status: refereed
date: 2026-09-28
round: attacks/round23-capture
uses: [S0039]
proofs: [attacks/round23-capture/52-exact-delta.md]
referees: [attacks/round23-capture/58-referee-52.md, attacks/round36-referee/referee-N75.md]
tags: [exact, capture, lower-bound]
statement_sha: 14752bf9dd97ba25
---

## Statement

$E(h)\ge h/2+1$ for all $h$; $E(h)\ge4$ for $h\ge3$, so $E(3)=E(4)=4$. The phase-value vector of a spanning family takes at least $2^{\lceil h/2\rceil}-1$ distinct values off $0$ (sharp for the gadget).

## Description

Via the radical-splitting lemma $p\ge2E(h-1-r(e))$ for admissible $e$ (Lemma 4.1, sharp on the gadget). Previously only $E(h)>(h-1)/3+1$ (Chevalley–Warning). Referee 58: all Correct, two text fixes; also $r(e)\le h-1$ always, so Conj 6.3 (cheap radical) is essentially a restatement of superlinearity ([[S0069]]). Closure frameworks are capped at linear (Sketch, via Hegedűs).

## Evidence

`attacks/round23-capture/REPORT.md` (Route 52; REFEREED route 58).

## History

- 2026-10-02 card created (backfill of round 23).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N75.md`): Correct. All clauses rechecked: Lemma 4.1 and the Thm 4.2 induction; Thm 2.2 circle and bit cases with the gadget upper bound; Thm 3.2 by RM duality; the gadget takes exactly $2^t-1$ values. |
