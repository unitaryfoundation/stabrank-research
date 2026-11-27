---
id: S2128
aliases: [S2128]
kind: proposition
title: "Fan chains with L >= 2 never attain rank for 0/1 vectors (settles S1063 for L >= 2)"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0920, S1062, S2127]
assumes: []
concludes: []
related: [S1063, S0925, S1221, S1222, S2129]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by:
tags: [fan-chain, rank-attainment, zero-one-target, truncated-spine, settles-S1063]
statement_sha: 05f2c9ca451d5f63
---

## Statement

Consider any fan chain (`S1062`, `S1063`): a single spine of $L$ blocks $\beta_0 = \beta_1 = \dots = \beta_{L-1} = 1$ (so each spine block $p_k$ for $0 \le k \le L - 2$ has $|\mathrm{ch}(p_k)| = 1$) whose block $p_{L-1}$ at level $L - 1$ branches into $\beta_L = s \ge 1$ leaf blocks $b_1, \dots, b_s$ at level $L$ ($M = 2L + 2s$), with **arbitrary** (parallel or unpairable) doubly non-flat leaf states at level $L$ and **arbitrary** quadratics $Q_k$ at all levels $k$.

For **every** $L \ge 2$, **every** $s \ge 1$, and **every** $0/1$ vector $t \in V \cap \{0,1\}^{2^n}$:

1. Applying the Truncated-Spine Edge Theorem (`S2127`) at cut level $k_0 = L - 1$ gives $\sum_{k=0}^{L-2} \beta_k = L - 1$ and $\beta^{\mathrm{nf}}_{L-1} \le \beta_{L-1} = 1$, hence
   $$\chi(t) \le M - (L - 2) = 2s + L + 2.$$
   In particular, for every $L \ge 3$ and every $s \ge 1$, $\chi(t) \le M - (L - 2) < M$.
2. Applying `S2127` at cut level $k_0 = L - 2$ (when $L \ge 2$) gives $\beta^{\mathrm{nf}}_{L-2} \le \beta^{\mathrm{br}}_{L-2} = 0$ (since $|\mathrm{ch}(p_{L-2})| = 1$, so $Z_{p_{L-2}} = F_{p_{L-1}}$ is a single flat), hence
   $$\chi(t) \le M - (L - 1) = 2s + L + 1 < M \qquad \text{for ALL } L \ge 2 \text{ and ALL } s \ge 1.$$

Consequently, no fan chain with $L \ge 2$ can ever attain full stabilizer rank $\chi(t) = M$ on any $0/1$ vector $t$, regardless of $s \ge 1$ and regardless of whether the $s$ doubly non-flat leaves are parallel or have unpairable quadratics. This settles the asymptotic question of `S1063` negatively (for $L = 1$, $e \le 2(L+1) = 4$ is bounded).

## Notes

Corollary 2.6 of `attacks/round30-structure/23-cell-01-rank.md`. Resolves `S1063`: cutting at $k_0 = L - 2$ leaves all $2s$ leaf states and the two level-$(L-1)$ states untouched in their basis form and collapses the spine on levels $0, \dots, L-2$ by $L - 1 \ge 1$.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.7): single-strand and two-strand spine fan bounds verified. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
