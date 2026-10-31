---
id: S3783
aliases: [S3783]
kind: theorem
title: 2-adic closure on an affine flat with an exceptional set
status: refereed
priority: high
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S0100, S4170]
assumes: []
concludes: []
related: [S2363, S3620, S3621, S2883, S3021]
proofs: [attacks/round35-repair/W2-A-note.md#sec-3, attacks/round31-argon/04-telescoping-block-elimination-dicke.md#thm-41]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, 2-adic, closure, ax-mceliece, affine-flats]
lean:
statement_sha: 8c62b58af3b13a27
---

## Statement

Let $k\ge2$, $F\subseteq\mathbb F_2^n$ an affine flat, $S,E\subseteq F$ with $S\setminus E\ne\emptyset$, and $a\ge\lceil\log_2|S\setminus E|\rceil$ an integer. Let $G=\sum_sb_s\tau_s\mathbf 1_{A_s}$ be a finite sum with $b_s\in\mathbb Q(i)$, $A_s\subseteq F$ affine flats and $\tau_s$ Clifford phases on $A_s$. Suppose $G=\mathbf 1_S$ on $F\setminus E$, and for every $s$
$$\Big\lceil\frac{2(\dim A_s-a)}k\Big\rceil+v_\varpi(b_s)\ \ge\ 3.$$
Then $S\setminus E\subseteq\mathrm{cl}_k(E)$. In particular, if $S\subseteq\Lambda_k$, then $|S|\le h_E(k)$.

## Description

Successor of the proved content of S2363(1). What was wrong with the root: the sealed Part 1 ($\dim V'_l\le2|\mathcal N_F(l)|+2$ and the neighbour count of its "Moreover") is false and is not in the route (R01: $n=7$, $k=2$, and the sieve pair at $n=5$). The route's Theorem 4.1(1) is a different statement, and that is what the dependents use.

Route Theorem 4.1(1) is the case $S=\Lambda_k\cap F$, $a=a_N$, $E=U(F)$, $G=\sum_{s\notin X(F)}b_s\tau_s\mathbf 1_{A_s}$. Stated here with a general $E$ and an exact identity only off $E$, because S2883 and S3021 apply it to exchanged pieces that match only off the discrepancy locus. The hypothesis holds if $\dim A_s\ge a+\frac k2(e+3)$ and $v(b_s)\ge-e$, for $k\ge2$; or, for $k\ge3$, if $\dim A_s\ge a-1+\lceil\frac k2(e+3)\rceil$. The second form is the threshold of S2883 and S3023; at $k=2$ it fails by one (R12).

The same pairing proves S3620 and W2-F's Lemma 1.1. The fibre dilution note of S2363 is this: $a$ counts the set $S\setminus E$, not $\mathrm{codim}\,F$.

The zero-loss restriction clause of S2363(1) needs no card: multiplying the identity by $\mathbf 1_F$ leaves every coefficient unchanged (route 30 Theorem 2.1, proof of (1)).

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 3.
- `attacks/round31-argon/04-telescoping-block-elimination-dicke.md`, Theorem 4.1(1).
- `attacks/round24-k5/04-slack.md`, Lemma 4.1, Theorem 4.2.
- `attacks/round35-repair/referee-R01.md`, S2363; `attacks/round35-repair/referee-R12.md`, S3023.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2363(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. Isolation with at most $a$ forms, pairing, and Ax-McEliece at $k\ge2$ all recheck, including negative $\dim A_s-a$ and empty $A_s\cap W$. Layer corollary follows from monomial separation. |
- 2026-10-30 $k\ge2$: the Gauss-sum lemma is S4170(1); attacks/round36-referee/Y1-report.md.
