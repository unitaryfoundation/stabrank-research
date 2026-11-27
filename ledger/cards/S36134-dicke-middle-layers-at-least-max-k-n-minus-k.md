---
id: S36134
aliases: [S36134]
kind: theorem
title: middle Dicke layers (NORM-BASED) - chi(D^n_k) >= max(k, n-k) - 582 sqrt(n log2(32n)) for sqrt(n) <= k <= n - sqrt(n); chi(D^n_(n/2)) >= n/2 - O(sqrt(n log n))
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0004, S0314, S36133]
assumes: []
concludes: []
related: [S0311, S33280, S0310]
proofs: [attacks/round54-second-layer/11-higher-layers.md]
referees: [attacks/round54-second-layer/13-referee-11.md]
superseded_by:
tags: [Dicke, lower-bound, NORM-BASED, linear, middle-layer]
lean:
statement_sha: bcd8692b4d86e278
---

## Statement

For all integers $n\ge1$ and $\lceil\sqrt n\rceil\le k\le n-\lceil\sqrt n\rceil$,
$$\chi(D^n_k)\ \ge\ \max(k,n-k)-582\sqrt{n\log_2(32n)}.$$

## Description

NORM-BASED. Put $k_0=\lceil\sqrt n\rceil$. Slice monotonicity [[S0314]] ($k-k_0$ coordinates restricted to $1$) gives $\chi(D^n_k)\ge\chi(D^{n-k+k_0}_{k_0})$, and [[S36133]] at layer $k_0$ gives $(n-k)-\frac12\sqrt n-12\sqrt n-576\sqrt{n\log_2(32n)}-\frac12$; the bit flip gives the bound with $k$. With $k_0\to\infty$ slowly the same argument gives $\chi(D^n_k)\ge(1-o(1))\max(k,n-k)$ whenever $\min(k,n-k)\to\infty$.

In the middle layer this doubles the known $\lceil(n-k+1)/2\rceil$ ([[S0311]]) and $\lfloor(n-k)/2\rfloor+2$ ([[S33280]]). Slicing is better than the direct layer-$k$ bound once $k\ge\sqrt n$ because blocks of size $2$ carry no rank ($W_2$ is a stabilizer state), which forces an additive loss of order $k$ in any bound of the form of [[S36132]].

## Evidence

`attacks/round54-second-layer/11-higher-layers.md`, Section 1.7 (Corollary G).

## History

- 2026-11-22 created in round 54 by line 11.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/13-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
