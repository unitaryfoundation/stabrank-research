---
id: S0480
aliases: [S0480]
kind: theorem
title: tower shape of a cheap rank-attaining decomposition on the full cube: depth > beta forces kappa(1 + max free run) > beta with rank-attaining non-stabilizer carries and a_max(V_Wj) >= j+1+run
status: deprecated
priority: normal
date: 2026-10-07
round: attacks/round28-amax
uses: [S0001, S0041, S0101, S0164, S0169, S4180, S4212, S4234]
assumes: []
concludes: []
related: [S0174, S0173, S0162, S0106, S0056, S0426]
proofs: [attacks/round28-amax/05-referee-r25-04.md]
referees: []
superseded_by: S4314
tags: [exact, 2-adic, exchange, lattice, tower]
statement_sha: 492805352bb903f6
---

## Statement

Let $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_ls_l$ be a rank-attaining decomposition with $M\le n^{2+\epsilon}$ whose pieces form a lattice-maximal basis $B$ of their span $V$ ([[S0101]]; such a basis exists and is again rank-attaining), with full-cube depth $e=e^{\min}(V,\mathbf 1_{\Lambda_5})$, classes $J_j$, $W_j$, carries $c_j$ ([[S0164]]), $\kappa$ the number of nonempty classes and $r_j$ the length of the free run following a nonempty level $j$. Then for every $T\le n^{3/5-\epsilon'}$, with $\beta=\frac25(T+1-a_N)-3$: (i) $e\ge e^*_T>\beta$; (ii) $e\le\sum_{J_j\ne\emptyset}(1+r_j)\le\kappa\,(1+\max_jr_j)$; (iii) for every nonempty level $j$: $a_{\max}(V_{W_j})\ge j+1+r_j$, $\chi(c_j)=|W_j|$, $c_j$ is not a stabilizer state when $|W_j|\ge2$, and $\bar c_{j-1}=\sum_{J_j}\mathbf 1_{A_h}$ over $\mathbb F_2$; (iv) if $a_{\max}(V_W)\le C\log_2|W|$ for every sub-web $W\subseteq B$ then $\kappa\ge e/(C\log_2M)>\beta/(C\log_2M)$; (v) $|W_{e-1}|\log_2|W_{e-1}|>\beta$.

## Description

The repaired form of [[S0174]]: the same tower picture, but stated on the full cube for a lattice-maximal rank-attaining basis, where the carries are genuinely the sub-sums of the decomposition, so rank-attainment ([[S0165]]) and the lattice-gap bound ([[S0169]]) apply to the same object. The link to the closure cost is (i): restricting the actual coefficients to $X=\mathbb F_2^n\setminus U_T$ gives a solution of the off-$U$ system of depth $\le e$, and Cor 10.6(1) of route 10 ([[S0054]]) forces $e^*_T>\beta$. (ii) is counting over the $e$ levels. (iii) is [[S0169]] applied to $c_{j+r_j}$ (the class $W_{j+r_j}=W_j$ carries a vector of exchange depth $j+1+r_j$) and [[S0165]]. (iv) substitutes a logarithmic lattice law, (v) is the Smith bound of [[S0103]] at the deep web. Under a logarithmic law a cheap decomposition must nest $\Omega(T/\log n)$ classes; without one, (iii) says the only way to be cheap is a span $V_{W_j}$ of large lattice exponent relative to its dimension, i.e. the growth of $A(M)$ ([[S0426]]).

## Evidence

`attacks/round28-amax/05-referee-r25-04.md` Section 12 (proof, five lines from the cited cards).

## History

- 2026-10-07 created in round 28 by the route 05 referee as the corrected form of S0174.
- 2026-10-30 Edge S0103 re-pointed to S4180: clause (v) uses $e^{\min}\le a_{\max}\le M\log_2M$, which stands; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 Edge S0165 re-pointed to S4212: target integral, levels below $e$; parts (1), (2) stand there; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 Clause (i) takes $e^*_T$ above the threshold, S4234 clause 4; attacks/round36-referee/Y7-report.md.
- 2026-10-31 Clause (i) carries the unrelated $\epsilon,\epsilon'$ of S0162. It needs $\epsilon<5\epsilon'$ and $n$ large: see `attacks/round36-referee/referee-N62.md` and S4214. Status unchanged, since no referee has judged this card.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R25.md`): Overclaimed. No relation between $\epsilon,\epsilon'$ and no large $n$ sealed. (i), (v) and the last inequality of (iv) need S4234(4): $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $n\ge n_0$. All else proved; one-line repair. |
- 2026-10-31 Overclaimed (referee R25): (i), (iv), (v) need $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $n$ large, from S4234(4). Added in S4314; see attacks/round37-referee/Y15-report.md.
