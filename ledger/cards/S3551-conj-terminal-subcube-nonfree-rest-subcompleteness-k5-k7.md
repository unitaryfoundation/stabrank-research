---
id: S3551
kind: conjecture
title: "Terminal subcube non-free rest sub-completeness for fixed-weight Dicke states at k in {5, 7}"
status: deprecated
priority: parked
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S0001, S0004, S2342, S2346, S3102, S3104, S3245, S3547]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S3552]
proofs: []
referees: []
tags: [conjecture, Dicke, subcube-decoupling, nonfree-rest, adaptive-cascade, s0622]
superseded_by: S3745
statement_sha: ae21ce0854541620
---

## Statement

There exists a fixed odd integer $k \in \{5, 7\}$ and an absolute constant $\delta \in (0, 1]$ such that for any stabilizer decomposition of $|D^n_k\rangle$ of rank $M \le n^{2.1}$, on the terminal subcube $\{0,1\}^{n_r}$ of dimension $n_r = \Omega_k(n / M^{1/(k-2)}) = \Omega(n^{0.3})$ produced by the depth-$r$ adaptive coordinate-pinning cascade (`S3246`, $0 \le r \le k - 3$) and three-regime subcube decoupling at $f_0 = T_*(n_r) + 1$ (`S3104`, `S3547`), the union of the free-coordinate-free rest flats $A_l^{\mathrm{rest}}$ ($\dim A_l > T_*(n_r)$, $f(A_l) \le T_*(n_r)$) covers at most $(1 - \delta)\binom{n_r}{k-r}$ points of $\Lambda_{k-r}(n_r)$.

## Context

This conjecture unifies the three-regime subcube decoupling of Route 41 (`S3103`–`S3104`) with the adaptive coordinate-pinning cascade of Route 48 (`S3245`–`S3246`) and [[S3547]]. By [[S3552]], it directly implies [[S0622]] and [[S0023]].

## History

- 2026-10-29 parked after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Gap: cascade, $A_l^{\mathrm{rest}}$, $f(A_l)$ undefined in cited cards Rewrite with defined objects before offering it as frontier.
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: its uses hold deprecated S3547, so it becomes tainted; S3745 is its well-posed form; the review marks it for rewriting.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the card cites S3246 for a "coordinate-pinning cascade", which it is not.
