---
id: S2108
aliases: [S2108]
kind: conjecture
title: "Conj - non-flat exact-region local bound (L2) - on every non-flat exact region of a multiplicity-mu basis the restricted Smith exponent is at most 2 ceil(log2 mu)"
status: refuted
priority: normal
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S2100]
assumes: []
concludes: []
related: [S1908, S1905, S0420, S0425, S2101, S2107, S2109, S2161, S2162, S2163, S2165, S2220, S2260, S2262, S2421, S2480, S2481, S2482, S2483, S2484, S2485, S2488, S4244]
proofs: []
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md]
superseded_by: S4244
tags: [conjecture, cells, multiplicity, smith, exact-region, round30]
lean:
statement_sha: f3982c36153400e5
---

## Statement

With the notation of [[S2100]], for every stabilizer basis $B=\{\tau_l\mathbf 1_{A_l}\}_{l\le M}$ of $V\subseteq\mathbb Q(i)^{2^n}$ of multiplicity $\mu\ge1$ and every realised non-flat cell $T\subseteq[M]$ ($\emptyset\ne\Omega_T\subsetneq A_T$, so $|T|\le\mu-1$),
$$\epsilon_T(V)\ \le\ 2\lceil\log_2\mu\rceil .$$

## Description

The local non-flat-cell half (L2) of the cell-closure conjecture [[S1908]] ([[S2101]], [[S2109]]). Together with the single-flat law [[S2107]] (L1), it implies [[S1908]] for all $\mu\ge1$. Because every cell of size $|T|=\mu$ is maximal in $\mathcal I(B)$ and hence a flat cell ($\Omega_T=A_T$), every non-flat cell satisfies $\rho_T\le|T|\le\mu-1$, so $\epsilon_T(V)\le\epsilon_T\le s(\mu-1)$ (resp. $s_{\mathbb R}(\mu-1)$ for real phase ratios).

Known cases (all proved in [[S2101]]): holds unconditionally for all $\mu\le5$ with arbitrary $\mu_4$ phases (since $\mu-1\le4$ and $s(1)=0$, $s(2)=2$, $s(3)\le3\le4$, $s(4)=5\le6=2\lceil\log_25\rceil$), for all $\mu\le7$ with real phase ratios (since $\mu-1\le6$ and $s_{\mathbb R}(6)=6=2\lceil\log_27\rceil$), and for all $\mu\le7$ on the affine-split real family $B^{\rm re}$ of [[S2103]]. Also holds at any $\mu$ whenever the ratio map on $\Omega_T$ has full image ([[S1905]]). First open cases: $\mu=6$ with $\mu_4$ phases ($|T|=5$, where $s(5)\le8>6$) and $\mu=8$ with real phase ratios ($|T|=7$, where $s_{\mathbb R}(7)\le8>6$).

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 1.4 and Section 3.1.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N48.md`, under this card.

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 checked by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): well-posed non-flat exact-region bound (L2); subflat-puncture cases proved in S2165 and S2220. Stays stated in general.
- 2026-10-30 round 35 flag, not independently checked: attacks/round35-repair/referee-X3.md reports this false at $\mu=8$ by its Example E. No card uses it.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N48.md`): Wrong. Conjecture false at real $\mu=8$: point states puncture a flat down to any $\pm1$ matrix; an explicit $7\times7$ matrix gives $\epsilon_T(V)=8>6=2\lceil\log_28\rceil$. |
- 2026-10-31 Refuted at real $\mu=8$ by attacks/round36-referee/referee-N48.md: explicit 64-state basis with $\epsilon_T(V)\ge8$; known cases in S4244; attacks/round36-referee/Y8-report.md.
