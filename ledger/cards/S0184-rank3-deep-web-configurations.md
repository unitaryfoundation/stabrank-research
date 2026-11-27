---
id: S0184
aliases: [S0184]
kind: lemma
title: deep webs of size 3 are same-flat, nested, a split, or a triangle of cosets
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100]
related: [S0183, S0185, S0057]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: [attacks/round29-depth/24-referee-r25-05.md, attacks/round36-referee/referee-N59.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-3, geometry]
statement_sha: 6536e1e0dd59e2ed
---

## Statement

Let $t=\sum_{j\le3}c_j\tau_j\mathbf 1_{A_j}$ be integral with independent stabilizer pieces and let $W=\{j:c_j\notin R\}$ be the deep web. If $|W|=2$ the two flats coincide. If $|W|=3$ then, after relabeling, exactly one holds: (c) $A_1=A_2=A_3$; (b') $A_3\subsetneq A_1=A_2$; (H) $A_2=A_1\sqcup A_3$ with $A_1,A_3$ complementary hyperplanes of $A_2$; ($\Delta$) there is a subspace $D$ and three distinct cosets $C_{12},C_{13},C_{23}$ of $D$ with $A_j=\bigcup_{k\ne j}C_{jk}$ (three of the four cosets of $D$ in a $(\dim D+2)$-flat), pairwise intersections $C_{jk}$ and empty triple intersection.

## Description

A point covered by exactly one support forces that coefficient to be integral, so the deep web covers each of its points at least twice; a flat is a union of two proper subflats only if they are complementary hyperplanes. The case split follows. Used for the rank-3 depth bound [[S0183]]; the pattern ("no private points" plus the hyperplane-union fact) is the input for a rank-$m$ configuration lemma on sparse unit-supported targets.

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` Lemma 2.0.

Referee: `attacks/round29-depth/24-referee-r25-05.md` (section S0184). Exhaustive check of the combinatorial core (every multiset of three nonempty flats with no private point is one of the four shapes): `uv run --with numpy python scripts/r29_24_flats.py 3` gives `{'c': 51, 'H': 77, "b'": 246, 'Delta': 84}`, 0 unclassified; $n=4$ (log `attacks/round29-depth/logs/r29_24_flats4.log`) gives `{'c': 307, 'H': 765, "b'": 3446, 'Delta': 1540}`, 0 unclassified.

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-10-10 refereed Correct by round 29 route 24 (`attacks/round29-depth/24-referee-r25-05.md`): no-private-point property, the two-subflat union fact and the case split re-derived; shapes exhaustive and mutually exclusive, checked exhaustively on $\mathbb F_2^3$ and $\mathbb F_2^4$. Statement unchanged. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N59.md`): Correct. No-private-point argument and flat-union lemma re-derived; case split exhaustive and exclusive; the triangle's cosets share one direction. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
