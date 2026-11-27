---
id: S33893
aliases: [S33893]
kind: theorem
title: singleton-class layer 2 - h_2(n) >= n for even n >= 8 and >= n + 1 for odd n >= 9; hence h_3(n) >= n for even n >= 10
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33890, S33892]
assumes: []
concludes: []
related: [S33565, S33891, S33894]
proofs: [attacks/round52-first-rungs/42-junk-charge-third-layer.md]
referees: [attacks/round52-first-rungs/50-referee-42.md]
superseded_by:
tags: [Dicke, restricted-class, lower-bound, parity]
lean:
statement_sha: b852b0ce8b967205
---

## Statement

With $h_k(n)$ as in [[S33892]]: $h_2(n)\ge n$ for even $n\ge8$, $h_2(n)\ge n+1$ for odd $n\ge9$, and $h_3(n)\ge n$ for even $n\ge10$.

## Description

At the covering bound of [[S33892]](2) ($n-1$ for even $n$, $n$ for odd $n$) every term covers a perfect (near-perfect) matching and every pair is covered once, so the decomposition is tight and [[S33890]] gives a term of dimension $\le2$, which covers at most $3$ pairs, against $\ge4$. The layer-3 bound follows from [[S33892]](1) with $n-1$ odd. Additive constants only. The same counting barrier holds at layer 2 (for $n=2^m$ the cosets $\{x\text{ even}:\sum x_ig_i=v\}$ give a $1$-factorisation by $n-1$ class terms meeting every slice), and parity is exactly what those cosets fail: all their junk is singly covered.

## Evidence

`attacks/round52-first-rungs/42-junk-charge-third-layer.md`, Section 1.3 (Theorem 1.5 and the layer-2 barrier).

## History

- 2026-11-22 created in round 52 by line 42.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/50-referee-42.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
