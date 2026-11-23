---
id: S35223
aliases: [S35223]
kind: theorem
title: polynomial group lemma at the trivial exponent - N(K) <= (2048/3) K^3 at layer 3 and N_2(K) <= 32 K^2 at layer 2, for every K
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35222]
assumes: []
concludes: []
related: [S34730, S34739, S35211, S34740, S35224]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: []
superseded_by: S35343
tags: [Dicke, third-layer, second-layer, junk, support-rank]
lean:
statement_sha: bc15eb95f5ca5c5f
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$ and $E^{(2)}_n=\{x:|x|\equiv2\ (4),\ |x|\ge6\}$. For every $n$, every set $G$ of $K$ stabilizer states on $n$ qubits and all coefficients $c_s$: if $f=\sum_{s\in G}c_ss$ vanishes on $E_n$, then $f$ is nonzero on at most $\frac{2048}3K^3$ points of weight $3$; if $f$ vanishes on $E^{(2)}_n$, then $f$ is nonzero on at most $32K^2$ points of weight $2$.

## Description

This replaces the super-polynomial bound $72\cdot2^KK^{3K}$ of [[S34730]] by a cubic one; it is better from $K=3$ on. At $K\le2$ the values $26$ and $2502$ of S34730 stay better. Proof: the support form (odd part, then the sieve $\frac12(f+iS^{\otimes n}f)=f\mathbf 1_M$, which is supported on $\Lambda_3$ and has at most $2K$ terms; at layer 2, the even part and $\frac12(f-S^{\otimes n}f)$) gives $N(K)\le S_3(2K)$ and $N_2(K)\le S_2(2K)$. Then apply [[S35222]]. No gap argument is used and nothing depends on face flats. The exponent $3$ is the trivial one: through [[S34740]] it gives only a linear $\chi(D^n_3)$. PG with $\beta<3$ ([[S34739]]) and $\beta<\frac32$ ([[S35211]]) stay open. Class consequence: [[S35224]].

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Lemma 1.0 and Theorem 1.5.3.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35343 (referee).
