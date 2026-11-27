---
id: S1927
aliases: [S1927]
kind: theorem
title: S1926 (bounded deep multiplicity off a sparse set at a layer k > 3 mu_0) implies chi(D^n_k) >= n^(2 + 1/(2 mu_0)), hence S0622 and the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0623, S1922]
assumes: [S1926]
concludes: [S0622, S0023]
related: [S1724, S1723, S1921, S1621, S0831, S0620]
proofs: [attacks/round30-structure/16-layer-multiplicity.md]
referees: [attacks/round30-structure/20-referee-16.md]
superseded_by:
tags: [reduction, Dicke, multiplicity, general-k, round30]
statement_sha: 90d8c53d8ed7a001
---

## Statement

If [[S1926]] holds with $\mu_0$ and $k$, then for all large $n$
$$\chi(D^n_k)\ \ge\ \frac1{2n+5}\Big(\frac14\Big(\frac{n-k+1}{k(\log_2n+2)}\Big)^k\Big)^{1/\mu_0}-1\ \ge\ n^{2+1/(2\mu_0)},$$
so [[S0622]] holds with $\epsilon=1/(2\mu_0)$ and [[S0023]] follows.

## Description

Put $L=(\frac{n-k+1}{k(\log_2n+2)})^k$ and apply [[S1922]] to the decomposition of S1926 with $\mu=\mu_0$ and $|H_{\mu_0}|\le L/2$: $L/2\le M+(4\lfloor n/2\rfloor+5)^{\mu_0}\sum_{j=1}^{\mu_0}\binom Mj\le2((2n+5)(M+1))^{\mu_0}$, using $\sum_{j=1}^\mu\binom Mj\le(M+1)^\mu-1$ and $M\le((2n+5)(M+1))^{\mu_0}$. So $(2n+5)(M+1)\ge(L/4)^{1/\mu_0}=n^{k/\mu_0}(\log n)^{-O(1)}$, and $k\ge3\mu_0+1$ gives $k/\mu_0-1\ge2+1/\mu_0$. Then [[S0623]]. The second hop is the shadow bound inside S1922 (S0821(ii) with S0060), not [[S0831]] (which needs [[S0828]] for every span) and not [[S0620]] (which needs a depth bound; at deep multiplicity $\le2$ one exists and gives near-dimension rank, [[S1921]]). Only deep pieces count, as in [[S1723]](b); no independence or rank attainment is used beyond $M=\chi(D^n_k)$.

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Theorem 5.2.

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 3): the use of the main inequality of [[S1922]] with $\mu=\mu_0\ge1$, $4\lfloor n/2\rfloor+5\le2n+5$, $\sum_{j=1}^\mu\binom Mj\le(M+1)^\mu-1$, $M\le((2n+5)(M+1))^{\mu_0}$, the first display, and the exponent ($k\ge3\mu_0+1$ gives $k/\mu_0-1\ge2+1/\mu_0$, the margin $1/(2\mu_0)$ absorbs the polylog) re-derived; $k\ge4$ as S0622 needs; S0023 via S0623. The threshold in $n$ is very large but finite. Assumes/concludes hygiene fine.
- 2026-11-27 Retired the goal priority of this proved reduction after settlement of the exact target [[S0023]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
