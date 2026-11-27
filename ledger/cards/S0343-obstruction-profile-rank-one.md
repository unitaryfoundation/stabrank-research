---
id: S0343
aliases: [S0343]
kind: theorem
title: closed route: the profile (weight-enumerator) rank of e_k is 1; Young-subgroup symmetrization over m blocks certifies at most C(m+k-1, k)
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: []
proofs: [writeup/series/08d_obstructions_profiles.tex, attacks/dicke-program/proofs/f2_and_profiles.tex]
referees: [attacks/round37-referee/referee-R23.md]
superseded_by:
tags: [Dicke, obstruction, closed-route]
statement_sha: 594fe75cff787db3
---

## Statement

Let $v_t(j)=\sum_{|x|=j}t(x)$ be the profile of $t\in\mathbb C^{\mathbb F_2^n}$ and $\varpi_d(n,k)$ the least number of stabilizer states of dimension $\ge d$ whose profiles span $e_k$. Then $\varpi_0(n,k)=1$ for all $n,k$; $\varpi_d(n,k)=1$ for $d\le\min(k,n-k)$ and $\varpi_2(n,k)=1$ for $1\le k\le n-2$; $\varpi_d(n,k)\le2$ whenever $\varpi_{d-1}(n,k)=1$ and $d\le n$; $\varpi_d(n,k)\le4$ for $d\le3$ when $\min(k,n-k)\le n-d$; $\varpi_n(n,k)\ge2$ for $1\le k\le n-1$. For a partition of $[n]$ into $m$ blocks, the block-profile rank is at most $\binom{m+k-1}k$, so no symmetrization over a Young subgroup with $m=o(n^{2/k})$ blocks certifies $\chi(D^n_k)=\Omega(n^2)$.

## Description

Note 8d, Theorems 3 and 4 (route record). Profiles of stabilizer states are phased weight enumerators; the MacWilliams identity (Proposition 2) relates the profile of $s$ to that of $\hat s$ by a Krawtchouk transform, and a point mass already has profile $e_k$. Table of restricted profile ranks for $n\le5$ by computation. Route closed: symmetrizing a decomposition loses everything unless $\Omega(n)$ blocks are kept at $k=2$.

## Evidence

`writeup/series/08d_obstructions_profiles.tex` (Proposition 2, Theorems 3 and 4, Table); source `attacks/dicke-program/proofs/f2_and_profiles.tex`; script `attacks/dicke-program/proofs/profiles_check.py`.

## History

- 2026-10-02 card created from Note 8d of the Dicke series (closed route).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R23.md`): Minor. All clauses hold. The proof of the $d-1\to d$ step assumes dimension exactly $d-1$ where the hypothesis gives at least $d-1$; repaired in one line. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
