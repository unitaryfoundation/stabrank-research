---
id: S3796
aliases: [S3796]
kind: theorem
title: block projection chi(D^(km)_k) >= chi(W_m^(x k)); F(D^n_k) = Theta_k(n^-k), F(W_n) = 9/(4n) for n >= 3
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0032]
assumes: []
concludes: []
related: [S0348, S0063, S0320]
proofs: [writeup/series/07_fidelity_and_blocks.tex]
referees: [attacks/round36-referee/referee-N80.md]
superseded_by:
tags: [round35, Dicke, W-state, fidelity]
lean:
statement_sha: bd1e0df500f792c6
---

## Statement

For every $k,m\ge1$, $\chi(D^{km}_k)\ge\chi(W_m^{\otimes k})$. The stabilizer fidelity satisfies $F(D^n_k)=\Theta_k(n^{-k})$, with $F(W_n)=9/(4n)$ for every $n\ge3$, and every decomposition $D^n_k=\sum_{j\le r}a_j\hat s_j$ into unit stabilizer states satisfies $r\|a\|_2^2\ge1/F(D^n_k)$.

## Description

Successor of S0348. The only change is the range $n\ge3$ on $F(W_n)$. At $n=1,2$ the sealed value exceeds $1$, while $F(W_1)=F(W_2)=1$ (R01). Note 7, Corollary 2 and S0032 state the range. Everything else is word for word, and R01 checked it: Note 7, Theorems 1 and 4, Corollary 2, Proposition 3.

The compound form is kept so that the dependents of S0348 re-point with no other change.

## Evidence

- `writeup/series/07_fidelity_and_blocks.tex`, Theorems 1, 4, Corollary 2, Proposition 3.
- `attacks/round35-repair/referee-R01.md`, S0348.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S0348.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N80.md`): Correct. Note 7 Theorems 1, 4, Corollary 2, Proposition 3 prove every clause; $C_1=9/4$ rechecked; odd-parity block projector keeps exactly block weights 1. |
