---
id: S34190
aliases: [S34190]
kind: theorem
title: singleton-class layer 2 with the sharp degree bound - h_2(n) >= n for even n >= 6, >= n + 1 for odd n >= 7, h_3(n) >= n for even n >= 8; h_2(4) = 3, h_2(5) = 5
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33890, S33892]
assumes: []
concludes: []
related: [S33891, S33893, S33894, S33565]
proofs: [attacks/round52-first-rungs/50-referee-42.md]
referees: []
superseded_by:
tags: [Dicke, restricted-class, lower-bound, parity]
lean:
statement_sha: 9069232e06bdf781
---

## Statement

With $h_k(n)$ as in [[S33892]]: $h_2(n)\ge n$ for every even $n\ge6$, $h_2(n)\ge n+1$ for every odd $n\ge7$, and $h_3(n)\ge n$ for every even $n\ge8$. Moreover $h_2(4)=3$ and $h_2(5)=5$.

## Description

Extends the range of [[S33893]] (even $n\ge8$, odd $n\ge9$, layer 3 even $n\ge10$) by using the exact dimension bound of [[S33890]], $d_s\le n-\max\{r\le n:\binom r2\text{ odd}\}$, instead of $d_s\le2$. At the covering bound ($n-1$ terms for even $n$, $n$ for odd $n$) every class term covers $\lfloor n/2\rfloor$ disjoint pairs and every pair is covered once, so the decomposition is tight. The exact bound gives a term of dimension $0$ for $n\equiv2,3\pmod4$ (top coefficient: $\binom n2$ is odd, and every flat of dimension $\ge1$ has even size), dimension $\le1$ for $n\equiv0$, and $\le2$ for $n\equiv1\pmod4$; such a term covers at most $1$, $2$, $3$ pairs ([[S33892]](2)), against $\lfloor n/2\rfloor$. This excludes the covering bound for even $n\ge6$ and odd $n\ge7$. Layer 3 follows from [[S33892]](1) with $n-1$ odd $\ge7$; with [[S33891]], $h_3(n)\ge n-1+[n\text{ even}]$ for all $n\ge8$. The thresholds are sharp: at $n=4$ the three states $|1100\rangle+|0011\rangle$, $|1010\rangle+|0101\rangle$, $|1001\rangle+|0110\rangle$ decompose $\delta_{4,2}$; at $n=5$ the near-$1$-factorisation $M_i=\{\{a,b\}:a+b\equiv2i\bmod5\}$ gives five states $|p\rangle+|p'\rangle$ (directions of weight $4$, so in the class), and covering gives $\ge5$. Additive constants only; no bearing on [[S33894]] or [[S33565]] beyond small $n$.

## Evidence

`attacks/round52-first-rungs/50-referee-42.md`, Section 1.3 (Sharpening) and Section 1.1 (top-coefficient remark).

## History

- 2026-11-22 created in round 52 by referee line 50 (review of line 42), as a sharpening of S33893.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
