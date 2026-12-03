---
id: S45301
aliases: [S45301]
kind: conjecture
title: Conj HF_qp^coh - every log2(64k^5)-cohesive list of at most k unit stabilizer states has a frame of at most 2^(A log2^a(2k)) unit stabilizer states with Gram eigenvalues in [1/2, 3/2], constants independent of n
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-far-gluing
uses: [S0001, S45300]
assumes: []
concludes: []
related: [S44101, S45302, S45180, S45220, S43742]
proofs: []
referees: []
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry, open]
statement_sha: 78ccc1ce858d8519
---

## Statement

There are constants $A\ge1$ and $a\ge1$ such that for every $k\ge1$ and every $n\ge1$, every list $X$ of at most $k$ unit stabilizer states on $n$ qubits that is $\tau_k$-cohesive in the sense of [[S45300]], with $\tau_k=\log_2(64k^5)$, has a list $U$ of at most $2^{A\log_2^a(2k)}$ unit stabilizer states on $n$ qubits with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$ and every eigenvalue of the Gram matrix of $U$ in $[\frac12,\frac32]$.

## Description

HF_qp ([[S44101]]) restricted to cohesive lists, with a two-sided window in place of the bare floor on $\lambda_{\min}$. By [[S45302]] it implies HF_qp, hence the goal [[S41800]] through [[S44102]], [[S39565]] and [[S41811]].

Cohesive means that the Lagrangians of the list cannot be split into two or more classes whose common codes $K_P$ pair with rank at least $\tau_k$. Lists whose close-pair graph (edges $D<\tau_k$) is connected are cohesive.

Known cases: lists with one Lagrangian (orthonormal rays); lists with at most $\log_2^{a-1}(2k)$ Lagrangians ([[S45180]], window $(\frac78,\frac98)$); lists whose Lagrangians lie on one geodesic chain ([[S45220]], window $(\frac12,\frac32)$, $a=2$). Not known: cohesive families with many Lagrangians that are not on one geodesic, such as several chains through a common close cluster.
