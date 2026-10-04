---
id: S0349
aliases: [S0349]
kind: theorem
title: chi(D^n_k) = ceil((n-k+1)/2) exactly at k = 1 and the six cells (4,2), (5,2), (6,2), (6,3), (7,3), (8,4) among n - k <= 7
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0311, S0314, S0371, S0328]
related: []
proofs: [writeup/series/06h_symmetries_and_tightness.tex, attacks/dicke-program/proofs/strengthenings.tex]
referees: []
superseded_by:
tags: [Dicke, exact-values, symmetry]
statement_sha: e67acbfef9b4f3ce
---

## Statement

Among the cells $(n,k)$ with $k\ge1$ and $n-k\le7$, equality $\chi(D^n_k)=\lceil(n-k+1)/2\rceil$ holds exactly at $k=1$ and at $(4,2)$, $(5,2)$, $(6,2)$, $(6,3)$, $(7,3)$, $(8,4)$; at the fifteen cells with $k\ge2$ and $5\le n-k\le7$ the bound is strict by at least one.

## Description

Note 6h, Theorem 3. The strict cells slice down to $(7,2)$, where [[S0328]] gives $5>4$. Theorem 1 of the same note (not carded): the Clifford symmetry group of a target permutes its optimal decompositions; Pauli and $(\mathbb 1+iP)/\sqrt2$ symmetries fix every term, qubit transpositions in general do not (the transposition $(13)$ on $W_4$), matchings of $W_{2m}$ form one $S_{2m}$-orbit. Corollary 2: the unique decompositions at $(5,2)$, $(6,2)$, $(7,3)$, $(8,4)$ are invariant under all symmetries, and for $n\ge5$ either every optimal decomposition of $D^n_k$ is $A_n$-invariant or there are at least $n$ of them.

## Evidence

`writeup/series/06h_symmetries_and_tightness.tex` (Theorems 1 and 3, Corollary 2); source `attacks/dicke-program/proofs/strengthenings.tex`.

## History

- 2026-10-02 card created from Note 6h of the Dicke series.
- 2026-10-04 `uses`: [[S0327]] replaced by [[S0371]] (S0327 deprecated and superseded by S0371 after the paper review of issue 1; the facts used here are unchanged).
