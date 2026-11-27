---
id: S35652
aliases: [S35652]
kind: conjecture
title: NQ3 - chi(D^n_3) >= c n^2 / log n for all large n
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S34670, S33281, S35651, S35653, S35654, S35511, S33280]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, open]
lean:
statement_sha: 0eae4cbbb5a5128e
---

## Statement

There are $c>0$ and $n_0$ such that $\chi(D^n_3)\ge c\,n^2/\log_2n$ for all $n\ge n_0$.

## Description

The near-quadratic third layer: CR ([[S34670]], $\chi(D^n_3)=\Omega(n^2)$) up to a logarithm. It implies [[S33281]] and lies in the window not blocked by layer 2 (only bounds above $n^2$ imply [[S1125]], [[S35511]]). Best known lower bound $\lceil n/2\rceil$ ([[S33280]]). Duplicate check: the $\Omega(n^2)$ form is S34670's CR; I found no card for the $n^2/\log n$ form.

Equivalent to the face-dimension target UD [[S35651]] ([[S35653]], [[S35654]]).

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.1.

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
