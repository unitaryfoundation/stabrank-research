---
id: S0348
aliases: [S0348]
kind: theorem
title: block projection: chi(D^(km)_k) >= chi(W_m^(x k)); F(D^n_k) = Theta_k(n^-k)
status: deprecated
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0063, S0032, S0320]
proofs: [writeup/series/07_fidelity_and_blocks.tex]
referees: []
superseded_by: S3796
tags: [Dicke, W-state, fidelity]
statement_sha: 963c55c71ac67d01
---

## Statement

For every $k,m\ge1$, $\chi(D^{km}_k)\ge\chi(W_m^{\otimes k})$. The stabilizer fidelity satisfies $F(D^n_k)=\Theta_k(n^{-k})$, with $F(W_n)=9/(4n)$, and every decomposition $D^n_k=\sum_{j\le r}a_j\hat s_j$ into unit stabilizer states satisfies $r\|a\|_2^2\ge1/F(D^n_k)$.

## Description

Note 7, Theorems 1 and 4, Corollary 2, Proposition 3. A postselected map sends $D^{km}_k$ to a nonzero multiple of $W_m^{\otimes k}$ (Note 7, Theorem 4); the block projection generalizes the bipartite restriction of Note 6 and is the reason the $W$ product $\gamma(a,b)$ ([[S0301]]) controls the second layer. The coefficient-norm inequality is the unconditional half of the Gram-conditioning discussion of [[S0340]]. Farrokh's exact value of $F(D^n_3)$ is [[S0063]].

## Evidence

`writeup/series/07_fidelity_and_blocks.tex`; source `attacks/dicke-program/proofs/exact_dicke_transfer.tex`, `attacks/dicke-program/proofs/layer_fidelity.py`.

## History

- 2026-10-02 card created from Note 7 of the Dicke series.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R01.md`): Overclaimed. $F(W_n)=9/(4n)$ sealed without range; false at $n=1,2$, where $F=1$. Proof gives $n\ge3$ (S0032). All other clauses proved. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: Overclaimed by a missing range only; S3796 has $n\ge3$ on $F(W_n)$; compound form kept so S2440, S3426 re-point with no other change.
