---
id: S3860
aliases: [S3860]
kind: lemma
title: Reed-Muller crossover dimension d_0^*(D,k), persistence, and values for k = 3, 5, 7
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041]
related: [S2980, S2986]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#sec-1, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N93.md]
superseded_by:
tags: [project-b, reed-muller, crossover, fixed-k]
statement_sha: e721177a3a4732a4
---

## Statement

For integers $D,k\ge0$ put $d_0^*(D,k):=\min\{d\ge D:2^{d-D}>D_k(d)\}$, with $D_k(d)=\sum_{j\le k}\binom dj$ as in [[S0041]]. Then $2^{d-D}>D_k(d)$ for every $d\ge d_0^*(D,k)$, and the values are

| $k\setminus D$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $8$ | $9$ | $12$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $3$ | $4$ | $8$ | $10$ | $11$ | $13$ | $14$ | $16$ | $18$ | $20$ | $24$ |
| $5$ | $6$ | $12$ | $14$ | $16$ | $18$ | $20$ | $21$ | $24$ | $26$ | $30$ |
| $7$ | $8$ | $16$ | $18$ | $21$ | $23$ | $25$ | $26$ | $30$ | $31$ | $36$ |

## Description

Successor of S2980(4) and of S2986(1). Persistence: $D_k(d+1)=D_k(d)+D_{k-1}(d)\le2D_k(d)$, so $2^{d-D}/D_k(d)$ is non-decreasing. S2983's and S2985's "for all $d\ge d_0^*$" needs this and neither card says so.

What changed. S2986 sealed $d_0^*(1,k)=7,11,14$. Those are wrong: $D_3(7)=64=2^6$ and $D_5(11)=1024=2^{10}$ are ties, and $D_7(14)=9908>2^{13}$, $D_7(15)=16384=2^{14}$ is a tie. The script has no row $D=1$. The other 27 entries are the route's table. The regime labels in S2980(4) are dropped: the regimes are in S3864.

## Evidence

- Route 35 section 1 table (27 entries); `scripts/r31_35_codim2_hull_kraft_check.py` Test 1 (not re-run).
- All 30 entries recomputed by hand in W2-E-note section 1; R11 had recomputed the 27 and the row $D=1$ independently.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2980(4) and S2986(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N93.md`): Correct. Persistence from $D_k(d+1)=D_k(d)+D_{k-1}(d)\le2D_k(d)$; all 30 table entries recomputed independently from binomials, each with both inequalities, including the ties at $D=1$ and $(k,D)=(3,12)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
