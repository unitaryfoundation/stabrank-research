---
id: S2106
aliases: [S2106]
kind: theorem
title: S2105 (bounded deep multiplicity off a sparse set at a layer k > 2 mu_0) implies chi(D^n_k) >= n^(2 + 1/(3 mu_0)), hence S0622 and the goal
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0004, S0623, S4196]
assumes: [S2105]
concludes: [S0622, S0023]
related: [S1926, S1927, S1922, S1621, S0620, S0045, S2146, S2150, S2263]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md, attacks/round36-referee/referee-N48.md]
superseded_by:
tags: [reduction, Dicke, multiplicity, cells, general-k, round30]
statement_sha: d8cf195089b71fcb
---

## Statement

If [[S2105]] holds with $\mu_0\ge1$ and $k\ge\max(3,2\mu_0+1)$, then for all large $n$
$$\chi(D^n_k)\ \ge\ \Big(\frac1{2(\mu_0+1)}\Big(\frac{n-k+1}{k\,(\log_2n+\frac{\bar e(\mu_0)+5}2)}\Big)^k\Big)^{1/\mu_0}-1\ \ge\ n^{2+1/(3\mu_0)},$$
so [[S0622]] holds with $\epsilon=1/(3\mu_0)$ and [[S0023]] follows.

## Description

Put $L=\big(\frac{n-k+1}{k(\log_2n+(\bar e(\mu_0)+5)/2)}\big)^k$ and apply [[S2104]] to the decomposition of [[S2105]] with $M=\chi(D^n_k)$, $\mu=\mu_0\ge1$ and $|H_{\mu_0}|\le L/2$:
$$\frac12L\ \le\ M+\mu_0\sum_{j=1}^{\mu_0}\binom Mj\ \le\ (\mu_0+1)(M+1)^{\mu_0},$$
using $\sum_{j=1}^{\mu_0}\binom Mj\le(M+1)^{\mu_0}-1$. Thus $(M+1)^{\mu_0}\ge\frac1{2(\mu_0+1)}L$, which gives the first inequality. Since $k\ge2\mu_0+1$, we have $k/\mu_0\ge2+1/\mu_0>2+1/(3\mu_0)$, and for large $n$ the margin $2/(3\mu_0)$ absorbs the polylogarithmic and constant factors. Since $k\ge3$, [[S0622]] holds with $\epsilon=1/(3\mu_0)$, and [[S0623]] implies [[S0023]]. Compare [[S1927]]: eliminating the $(2n+5)^{\mu_0}$ ladder factor via truncated cell closure lowers the required layer from $k\ge3\mu_0+1$ to $k\ge2\mu_0+1$ (so $\mu_0=2$ works already at $k=5$).

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 4.2 (Theorem 4.4).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): reduction from S2105 to S0622 and S0023 via S2104 and S0623 verified. Status set to refereed.
- 2026-10-30 At $\mu_0=4$ the sealed inequality still holds for large $n$ by slack (attacks/round36-referee/Y3-note.md, N3); other $\mu_0$ unchanged. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N48.md`): Minor. Route rests on S2104 at $\bar e(4)=4$. With S4196 at $\mu_0=4$ the budget $L_4/2$ overshoots $L_5/2$; the slack in $(\mu_0+1)(M+1)^{\mu_0}$ repairs this for large $n$. |
- 2026-11-27 Retired the goal priority of this proved reduction after settlement of the exact target [[S0023]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
