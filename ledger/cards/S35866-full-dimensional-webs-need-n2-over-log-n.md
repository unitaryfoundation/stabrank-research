---
id: S35866
aliases: [S35866]
kind: proposition
title: NORM-BASED - in a decomposition of D^n_2 the terms supported on all of Even either cancel identically or leave a support that the other terms must cover with 2^(n - 1 - 12 sqrt(K log2 2K)) points; all-full decompositions need c n^2 / log n terms
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S2303]
assumes: []
concludes: []
related: [S35660, S35864, S35860]
proofs: [attacks/round54-second-layer/03-adversary.md]
referees: []
superseded_by: S4103
tags: [Dicke, second-layer, uncertainty, giant-web, restricted-class, NORM-BASED]
lean:
statement_sha: 013bcd86a3a0a342
---

## Statement

Let $\delta_{n,2}=\sum_{s\in T_f}c_ss+\sum_{s\in T_p}c_ss$ where every $s\in T_f$ has support $\mathrm{Even}_n=\{x:|x|\text{ even}\}$ and every $s\in T_p$ has support a proper affine subflat of $\mathrm{Even}_n$ of dimension $d_s$, and let $K=|T_f|$. If $\sum_{s\in T_f}c_ss$ is not identically zero on $\mathrm{Even}_n$, then $\binom n2+\sum_{s\in T_p}2^{d_s}\ge2^{\,n-1-12\sqrt{K\log_2(2K)}}$. In particular, if $T_p=\emptyset$ then $K\log_2(2K)\ge(n-1-2\log_2n)^2/144$.

## Description

Round 53's flat dichotomy ([[S35660]], from the uncertainty principle [[S2303]](2)) on the flat $W=\mathrm{Even}_n\cong\mathbb F_2^{n-1}$: the sum of the full terms is a nonzero combination of $K$ full-support $\mathbb Z_4$-quadratic phases, so its support has at least $2^{n-1}/2^{12\sqrt{K\log_2(2K)}}$ points, and it lies in $\Lambda_2\cup\bigcup_{T_p}\mathrm{supp}\,s$. Every decomposition has this form after the even projection.

Meaning: a giant web with $o(n^2/\log n)$ terms must contain partial terms of total size $2^{n-o(n)}$ (or a zero sub-sum of full terms, i.e. padding, which can be deleted). The layer-1 web [[S35860]] has exactly this shape: two full terms and $O(m\log m)$ partial terms of total size $2^{m-2}$. Probably close to known full-support statements of round 51; duplicate check advised.

## Evidence

`attacks/round54-second-layer/03-adversary.md`, Section 1.5 (Proposition 1.6).

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); deprecated in favour of S4103 (referee).
