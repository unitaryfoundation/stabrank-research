---
id: S0184
aliases: [S0184]
kind: lemma
title: deep webs of size 3 are same-flat, nested, a split, or a triangle of cosets
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100]
related: [S0183, S0057]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: []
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

## History

- 2026-10-02 created in round 25 by agent 05.
