---
id: S48007
aliases: [S48007]
kind: theorem
title: "Polynomial extent for products on a common partition and a weighted extension across blocks"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S2301, S43900]
assumes: []
concludes: []
related: [S42120, S43860, S44100, S44180, S4544, S44460, S43861]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [extent, rank-extent, block-product, anticommuting, NORM-BASED]
statement_sha: 2a40a186c177c912
---

## Statement

Fix a partition into blocks of at most $b\ge1$ qubits, and put $D=2^b$. For $k$ stabilizers $s_i$ set $K=\sum_i\prod_B 3/(2+2^{-e_B(s_i)})$, where $e_B$ is the block entropy in bits. For $v$ in the span of the $Cs_i$ with one Clifford $C$,
$$
 \xi(v)\le K^{2\alpha}\|v\|^2,\qquad \alpha=0.783(D+1).
$$
For $D=2,4,8,16$ one can take $\alpha=2.04915,3.61003,6.738,13$ respectively. For block products $K=k$. When each term has sum of block entropies at most $W$, $K\le k(6/5)^W$.

## Description

NORM-BASED. The extent consequences of [[S44100]] and [[S44180]] become polynomial for fixed $b$ and $W=O(\log k)$. No frame conditioning is claimed. A pair of anticommuting signed Pauli projections suffices for reconstruction even though the projections are nonorthogonal. The two reconstruction inequalities and Hölder bound the weight lost from every projected list. Count the axes anticommuting with the cheapest projection to contradict those bounds. This is a restricted version of [[S42120]].

## Evidence

Sections 6.1–6.2. The verifier checks the endpoint inequalities in (13) with rational log and exponential enclosures.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
