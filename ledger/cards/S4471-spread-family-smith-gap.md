---
id: S4471
aliases: [S4471]
kind: proposition
title: The spread family on F_2^4 has six full-support phases with Smith exponents 0,2,2,2,2,6, a gap in the 2-adic chain
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0100, S4470]
assumes: []
concludes: []
related: [S0544, S4370, S0420, S1485]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T05.md]
superseded_by:
tags: [round39, full-support, chain, gap, smith-normal-form, example]
lean:
statement_sha: 75120ab8fc137f27
---

## Statement

On $\mathbb F_2^4$ let $(\alpha_j,\beta_j)_{j\le5}$ be $(x_1,x_2)$, $(x_3,x_4)$, $(x_1+x_3,x_2+x_4)$, $(x_1+x_2+x_3,x_1+x_4)$, $(x_2+x_3,x_1+x_2+x_4)$, $q_j=\alpha_j+\beta_j+\alpha_j\beta_j$, $\tau_0=1$, $\tau_j=(-1)^{q_j}$. Then $8\delta_0=3+\sum_{j=1}^5\tau_j$, the six phases are independent, the Smith exponents over $R$ of their matrix are $(0,2,2,2,2,6)$, and for the chain of S4470, $\dim C_t=1,1,5,5,5,5,6$ at $t=0,\dots,6$, with $\delta_0\in C_6\setminus C_5$.

## Description

The sets $\{q_j=0\}$ are the five $\mathbb F_4$-lines of $\mathbb F_4^2$, a spread of $\mathbb F_2^4$, so the nonzero points are partitioned and the identity holds pointwise. The matrix has the row lattice of $N\sim1\oplus2(J_5-I_5)$, and $J_5-I_5$ has Smith form $(1,1,1,1,4)$ at 2. So gaps in the Smith form exist for Clifford phases: "no gaps" is false, even at $M=6$. This is the $J-2I$ pattern of S0544 realised on dimension 4, with $e_B=6$ while $\deg\delta_0=4$. The depth $6$ is a feature of the basis: the span contains $16$ phases from Hermitian forms, and $4\delta_0=(1+\tau_1)(1+\tau_2)$ has depth $4$ once $\tau_1\tau_2$ is admitted. The unit support of the dual vector has size $6<2^{6/2}$, so weight is not at least $2^{D/2}$.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 2, Proposition 2.1, Remark 2.2.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T05.md`): Correct. The 15 nonzero points listed and partitioned; identity checked on atoms; $N\sim1\oplus2(J_5-I_5)$, $\det N=128$, Smith $(1,2,2,2,2,8)$; $C_5=C_2\subseteq\mathrm{RM}(2,4)$ excludes the degree-4 $\delta_0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
