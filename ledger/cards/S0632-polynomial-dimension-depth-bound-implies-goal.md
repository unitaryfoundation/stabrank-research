---
id: S0632
aliases: [S0632]
kind: theorem
title: a positive answer to S0631 (a_max <= n^(1-delta) at dimension <= (4n)^(2+eps)) gives chi(D^n_k) >= n^(2+eps) for k > (2+eps)/delta, hence the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0620, S0623, S4180]
assumes: [S0631]
concludes: [S0622, S0023]
related: [S0630, S0634, S0627]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction, qubits, general-k]
lean:
statement_sha: b17f9b2b53df1e3a
---

## Statement

Suppose $\delta\in(0,1)$, $\epsilon>0$ and, for all large $n$, every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ with $\dim V<(4n)^{2+\epsilon}$ has $a_{\max}(V)\le n^{1-\delta}$ ([[S0631]]). Then for every integer $k\ge3$ and all large $n$, $\chi(D^n_k)\ge\min\{(4n)^{2+\epsilon},\ k^{-2k}n^{k\delta}\}$; taking $k>(2+\epsilon)/\delta$ gives $\chi(D^n_k)\ge n^{2+\epsilon}$ ([[S0622]]) and $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$ ([[S0023]]). The same holds if the hypothesis is only that rank-attaining spans $V$ of $\mathbf 1_{\Lambda_k}$ of that dimension have $e^{\min}(V,\mathbf 1_{\Lambda_k})\le n^{1-\delta}$, at that one $k$.

## Description

Proof: if $\chi(D^n_k)<(4n)^{2+\epsilon}$, a rank-attaining span $V$ has $e^{\min}(V,\mathbf 1_{\Lambda_k})\le a_{\max}(V)\le n^{1-\delta}$ ([[S0103]]); the layer depth inequality [[S0620]] with $T_e+1\le k\log_2n+4k+\frac k2n^{1-\delta}\le kn^{1-\delta}$ (large $n$) gives $(n/k)^k\le\chi\,(kn^{1-\delta})^k$. (For $\delta\ge1$ the hypothesis forces depth $\le1$ and the bound is $\Omega((n/\log n)^k)$.) Transfer by [[S0623]]. This is Cor 5.4 of the route file, the contrapositive of the dichotomy [[S0630]], with the exponent made explicit: the $T$-exponent obtained is $2+\epsilon$, limited by the dimension window and not by $\delta$.

## Evidence

`attacks/round29-depth/01-general-k.md` §5 Corollary 5.4, §7 Theorem 7.1.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §7: direct proof from [[S0620]] re-done; $T_e+1\le k\log_2n+4k+\frac k2n^{1-\delta}\le kn^{1-\delta}$ for large $n$ as $\delta<1$; the hypothesis here, with $\dim V<(4n)^{2+\epsilon}$, is implied by the positive answer to [[S0631]], which has $\le$). Status set to refereed.
- 2026-10-10 the hypothesis [[S0631]] was answered no the same day ([[S0667]]: two-strand chains have $a_{\max}\ge2n-2\lceil\log_2n\rceil-4$ at dimension $4L+2$). The implication stands but is void; the live forms are [[S0624]] (layer-specific) and [[S0744]] (enlargement).
- 2026-10-30 Edge S0103 re-pointed to S4180: only $e^{\min}\le a_{\max}$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): [[S0631]] is deprecated, so this reduction no longer bears on an open card.
