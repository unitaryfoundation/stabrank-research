---
id: S4552
aliases: [S4552]
kind: theorem
title: Chain theorem for T - t log2(2t) >= (beta/8 - o(1)) n^2, exact and robust, a factor 1/beta = 4.38 above the universal rank-extent bound
status: refereed
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S0040, S2300, S4550]
assumes: []
concludes: []
related: [S2301, S2305, S4391, S4394, S4554]
proofs: [attacks/round40-conditioning/M02-note.md]
referees: [attacks/round40-conditioning/referee-U03.md]
superseded_by:
tags: [T-state, block-elimination, approximate-rank, lower-bound, round40]
lean:
statement_sha: 536f6d5ca505b011
---

## Statement

Let $F=\cos^2(\pi/8)$, $\beta=\log_2(1/F)$, $V$ the span of $t\ge1$ stabilizer states on $n$ qubits, $\pi=\|P_VT^{\otimes n}\|^2>0$, $L=\log_2(2t)$, $J=\beta n-2L-2-\log_2(1/\pi)$. If $J\ge0$ then $t\ge\lfloor J\rfloor+1$ and $t\ge J^2/(8\beta L)$. Consequently, for every fixed $0\le\delta<1$, $t=\chi_\delta(T^{\otimes n})$ satisfies $t\log_2(2t)\ge(\frac\beta8-o(1))n^2$.

## Description

S4391 and fidelity give $tL\ge(\beta n-\log_2(1/\pi))^2/8$, main term $\frac{\beta^2}8n^2$. Here the main term is $\frac\beta8n^2$, with $\beta=0.2284$. At $n=1000$, exact case, this is $t\ge1890$ against about $630$. The exponent does not change, see S4554.

Proof: follow one chain instead of the tree of S2301. At step $j$ the list lies in a code $\mathcal A_j$ and $\pi_j\ge\pi2^{-j-2}$ is the captured mass of the projected target. Cluster as in S2300(2) at threshold $(2t)^{-1}$, but with a budget $\log_2\dim\le\kappa_j=(J-j)/\beta$. By S4550 every cluster code has mass at most $\pi_j/(4t^2)$. A run with no overlap left is impossible: near-orthogonality gives $\pi_j\le2\sum_a\|P_av\|^2$. So some merge is blocked by the budget, and the larger of the two clusters has more than $\frac12+\frac{\kappa_j}{4L}$ terms. Cauchy-Schwarz over its group gives $g$ with $\pi_{j+1}\ge\frac12\pi_j(1-\frac1{2t})^2$. So every generator costs one bit of mass, that is $1/\beta=4.38$ qubits of budget, and the sum of the block sizes over $j\le J$ is the bound. The term $D$ of S2301 plays no role, and blocks are limited by $n$ and not by $\log_2\xi$: that is the whole gain.

Uses only $\|P_Hv\|^2\le2^{-\beta\mathrm{rk}H}$, so it holds for $\phi^{\otimes n}$ with any non-stabilizer qubit state and for any unit vector with this decay.

## Evidence

`attacks/round40-conditioning/M02-note.md`, Section 3, Theorem 3.1, with tests at $t=1,2$ and on product codes.

## History

- 2026-10-31 created in round 40 by agent M02.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U03.md`): Correct. (3.1) to (3.6), the update, block disjointness and $\sum_{j\le\lfloor J\rfloor}(J-j)\ge J^2/2$ all check. S2300(2) is cited exactly. Only S4550 enters beyond clustering. The robust consequence follows. |
