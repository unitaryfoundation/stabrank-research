---
id: S0831
aliases: [S0831]
kind: theorem
title: the logarithmic enlargement law S0828 gives chi(D^n_k) >= c n^(k/C-1)/polylog at every k, so chi(T^m) is superpolynomial
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S0101, S0740, S0302, S0303]
assumes: [S0828]
concludes: [S0023]
related: [S0633, S0359, S0360]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [reduction, relaxed, enlargement, log-law, round29]
statement_sha: f744ed0c58f06b1b
---

## Statement

If [[S0828]] holds with constants $C,C_0$, then for every $k\ge2$ and all large $n$, $\chi(D^n_k)\ge c_{k,C,C_0}\,n^{k/C-1}(\log n)^{-k/C}$; hence $\chi(T^{\otimes m})=m^{\omega(1)}$ and in particular [[S0023]].

## Description

No assumption on the goal is needed: $M=\chi(D^n_k)\le n^k$, so the law gives $V'\ni\mathbf 1_{\Lambda_k}$ with $\dim V'\le(nM)^C$ and depth $e\le C_0(k+1)\log_2(2n)+1$; [[S0740]] (span form) with $T=O_k(\log n)$ gives $(nM)^C\ge c(n/\log n)^k$. Transfer by [[S0302]], [[S0303]] at every $k$ (as in route 01's S0633). Only the layer and one rank-attaining span are used.

## Evidence

`attacks/round29-depth/11-enlargement.md` Proposition A.1(2),(3).

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 10): depth bound $e\le C_0(1+(k+1)\log_2n)+1$, $T=O_k(\log n)$, the solve for $M$ and the transfer at every $k$ re-derived. `uses` + S0101. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Correct. $e\le C_0(k+1)\log_2(2n)+1$, [[S0740]] at $T=\lceil\frac k2(e+3)\rceil+a_N$, exponent arithmetic and transfer all check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
