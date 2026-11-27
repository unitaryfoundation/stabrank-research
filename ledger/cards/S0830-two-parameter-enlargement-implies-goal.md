---
id: S0830
aliases: [S0830]
kind: theorem
title: a positive answer to S0829 (enlargement law with a + 2b < 1, any C) implies the goal S0023
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S0101, S0740, S0629]
assumes: [S0829]
concludes: [S0023]
related: [S0634, S0744, S0747, S0746]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md, attacks/round36-referee/referee-N40.md]
superseded_by:
tags: [reduction, relaxed, enlargement, round29]
statement_sha: 7fa7d92f0c7c837d
---

## Statement

If [[S0829]] holds with constants $C,C_0,a,b$, $a+2b<1$, then $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for some $\epsilon>0$ and all large $m$ ([[S0023]]). It suffices that the law holds for rank-attaining spans of the layers $\mathbf 1_{\Lambda_k}$ and for $t=\mathbf 1_{\Lambda_k}$ only.

## Description

If the goal fails, [[S0629]] gives infinitely many $n$ with $M=\chi(D^n_k)<(4n)^{2+\epsilon}$ at every $k$. Apply the law to a rank-attaining span of $t=\mathbf 1_{\Lambda_k}$: $K\le(4n)^{C(3+\epsilon)}$ and $e\le C_0n^{a+b(2+\epsilon)}+1$. [[S0740]] (span form, route 07 Theorem 0.1) at $T=\lceil\frac k2(e+3)\rceil+a_N$ gives $\frac12(n/k)^k\le K(T+1)^k$, false for large $n$ once $k(1-a-b(2+\epsilon))>C(3+\epsilon)$. Transfer [[S0303]]. Generalises [[S0744]]/[[S0747]] (where $b=0$).

## Evidence

`attacks/round29-depth/11-enlargement.md` Proposition A.1(1),(3).

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 10): choice of $T$ against S0740's threshold, $K\le(4n)^{C(3+\epsilon)}$, order of quantifiers ($\epsilon$, then $k$, using the uniformity of S0629) re-derived; the enlargement dimension enters only through $K$ and is beaten by the layer exponent. `uses` + S0101. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Correct. $T=\lceil\frac k2(e+3)\rceil+a_N$ meets the S0740 threshold, $K\le(4n)^{C(3+\epsilon)}$, and the order $\epsilon$, $k$, $n$ is legal because S0629 is uniform in $k$. |
- 2026-10-30 Referee N40: the proof is a contradiction through S0629; no separate transfer is invoked. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
