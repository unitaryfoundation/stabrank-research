---
id: S3773
aliases: [S3773]
kind: lemma
title: quarter-hull support on parity sub-hulls of every active 3-cell without valuations
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S3761, S3762]
related: [S2981, S2983, S2985, S3772]
proofs: [attacks/round35-repair/recard-35-report.md#6-2]
referees: [attacks/round36-referee/referee-N80.md]
superseded_by:
tags: [project-b, parity-sub-hull, reed-muller]
statement_sha: bfd481d44e2c22ac
---

## Statement

In the setting of [[S3762]], let $m=3$, with $c_l\in\mathbb C\setminus\{0\}$ arbitrary. Then there is $\pi\in\{\hat q_{12},\ \hat q_{13},\ \hat q_{12}\oplus\hat q_{13}\}$ such that $g_T^H$ has no zero on $\{x\in F_*(T,a):\pi(x)=0\}$, and $|\mathrm{supp}(P_T^{\ne0}|_{F_*(T,a)})|\ge\frac14|F_*(T,a)|$.

## Description

Not in route 35. The route proves this size bound only for the depth pattern of [[S3772]]; S2983(3) and S2985(1) use it for 3-cells with no such hypothesis. Referee R11 records the same observation in its note on S2983.

Put $A=c_{l_2}\zeta_{12}^*$, $B=c_{l_3}\zeta_{13}^*$, so the atom values of [[S3762]] are $\eta_0$, $\eta_0-2A$, $\eta_0-2B$, $\eta_0-2A-2B$. The first is nonzero. If $\eta_0\ne2A$ take $\pi=\hat q_{13}$. If $\eta_0=2A$ and $\eta_0\ne2B$ take $\pi=\hat q_{12}$. If $\eta_0=2A=2B$, the last value is $-\eta_0\ne0$; take $\pi=\hat q_{12}\oplus\hat q_{13}$. In each case $\pi(x_0)=0$ and $\deg\pi\le2$, so $1\oplus\pi$ is nonzero of degree $\le2$ and the Reed-Muller minimum distance gives the bound.

## Evidence

`attacks/round35-repair/recard-35-report.md`, section 6.2. Needs an independent referee: this proof is new in round 35.

## History

- 2026-10-30 created in round 35 by agent recard-35 to cover the 3-cell clause of S2983(3) and S2985(1) outside the route's depth pattern.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N80.md`): Correct. Three choices of $\pi$ cover every case of the atom values of S3762; $\deg\pi\le2$, $\pi(x_0)=0$, Reed-Muller gives one quarter, also at $d\le1$. $P_T^{\ne0}$ is the nonzero indicator. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
