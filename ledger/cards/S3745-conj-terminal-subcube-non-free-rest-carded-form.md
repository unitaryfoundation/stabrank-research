---
id: S3745
aliases: [S3745]
kind: conjecture
title: Rank-attaining decompositions below n^2.1 admit a terminal subcube meeting the hypotheses of S3744 at (k, R) = (5, 1) or (7, 2)
status: stated
priority: parked
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S3744]
assumes: []
concludes: []
related: [S3551, S3746, S3225, S4041]
proofs: []
referees: []
superseded_by:
tags: [Dicke, super-quadratic, subcube-cascade, conjecture]
lean:
statement_sha: 125c1f4af6bd4daf
---

## Statement

There are $(k,R)\in\{(5,1),(7,2)\}$ and $\delta_0\in(0,1/4]$ such that for all sufficiently large $n$ with $\chi(D^n_k)\le n^{2.1}$, some rank-attaining decomposition of $\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$ admits a coordinate subcube $\mathcal Q$ satisfying all hypotheses of [[S3744]] with these $k,R,\delta_0$ and $M=\chi(D^n_k)$.

## Description

Well-posed form of [[S3551]], which cannot be used as sealed: its cascade cites [[S3246]] (a coefficient lock), and $A_l^{\mathrm{rest}}$, $f(A_l)$ are undefined in the cited cards. Its depth range $0\le r\le k-3$ with layer $k-r$ also misses $n^{2.1}$ over most of the range. With $n_r\approx n/M^{1/(k-2)}$ the slicing bound gives at best $M\gtrsim n^{(k-r)(k-2)/(2k-2-r)}$, with exponents $15/8$, $12/7$, $3/2$ at $k=5$ and $35/12$, $30/11$, $5/2$, $20/9$, $15/8$ at $k=7$. At $k=5$ all of these are below 2, and at $k=7$ only $r\le3$ passes 2.1.

This card follows Conjecture 4.12 of `attacks/round32-krypton/15-referee-wave3-and-round32-audit.md`: the layer stays $k$, the pairs $(k,R)$ are the ones with $R+1<k/2$, and the bound is on the non-free rest only.

## Evidence

Reduction to [[S0622]] in [[S3746]].

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as the well-posed form of S3551.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: reads the hypotheses of S3744, so it now asks for $a_{\mathrm{full}}(\mathcal Q)\le2$; a stronger conjecture than as written.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
