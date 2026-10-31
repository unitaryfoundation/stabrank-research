---
id: S0049
aliases: [S0049]
kind: theorem
title: K=2 class theorem: multiplicity <= 2 families need n^k / polylog
status: refereed
date: 2026-09-29
round: attacks/round24-k5
uses: [S0040, S0041, S0047]
proofs: [attacks/round24-k5/02-schur.md, attacks/round23-capture/46-referee-41.md, attacks/round23-capture/41-shattered.md]
referees: [attacks/round24-k5/06-referee-02.md, attacks/round36-referee/referee-N75.md]
tags: [capture, Dicke, class-theorem]
statement_sha: 96e3ebc15c6abe17
---

## Statement

Let $S$ be a family of $M$ stabilizer states such that every point off the low supports lies in at most two high supports ($K=2$), with arbitrary Clifford phases and arbitrary low pieces. If $\mathrm{cap}_M(D^n_k)\ge1-\delta^2$ for this family then $M\ge c_k(1-\delta^2)\,n^k/\log^{k+1}n$. In the anchored form (41 Conj 4.7, strong version): $\sum_{\mathrm{Anc}}|P_j\cap\Lambda|\le MD_k(T)$.

## Description

02 Thm 5.3 and Thm 4.1 (proving 41 Conj 4.7 / 4.7'), with Cor 46.2 (round 23) as the earlier unconditional multiplicity-two class. Tools: mod-$2^r$ closure and exact $\mathbb Z[i]$ kernel webs of bounded 2-adic depth. Superquadratic at $k=5$ on the class. Does not transfer to $T$: padding forces multiplicity $\ge3$ (43 Cor 3.3). What breaks at $K\ge3$: non-additive (Haar-doubling) propagation, 2-adic depth, unbounded $K$ ([[S0051]]).

## Evidence

`attacks/round24-k5/REPORT.md` (REFEREED route 06 on 02).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N75.md`): Minor. Thm 5.3 and Thm 4.1 prove both clauses, rederived in full. The sealed text leaves $T$, Anc and $P_j$ unbound; the one-line repair is in Notes. |
- 2026-10-31 Route 41 was pruned though `attacks/round23-capture/46-referee-41.md` depends on it; restored from git and named here, per `attacks/round36-referee/referee-N75.md`.
