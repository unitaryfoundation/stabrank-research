---
id: S0105
aliases: [S0105]
kind: proposition
title: rigid tower V1^(x m) of dimension 2^m with an integral vector of exchange depth exactly m = log2 M
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101, S0104, S4180]
related: [S0106]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md, attacks/round36-referee/referee-N39.md]
superseded_by:
tags: [exact, 2-adic, exchange, rigid, example]
statement_sha: b755617db23a3c31
---

## Statement

Let $V_1=\mathrm{span}(\mathbf 1,\ i^{x_1}(-1)^{x_2})$ on two qubits and $t_1=\varpi^{-1}(i^{x_1}(-1)^{x_2}-\mathbf 1)$. For every $m\ge1$ the space $V_1^{\otimes m}$ has dimension $M=2^m$ and exactly $2^m$ stabilizer rays (the product states $i^{\epsilon\cdot u}$, $u_j=x_{j1}+2x_{j2}\in\mathbb Z_4$, $\epsilon\in\{0,1\}^m$), $t_1^{\otimes m}$ is integral, and $e^{\min}(V_1^{\otimes m},t_1^{\otimes m})=a_{\max}(V_1^{\otimes m})=m=\log_2M$. Moreover $\chi(t_1)=2$ and $e^{\min}(t_1)=0$ via $t_1=(i-1)\mathbf 1_{\{x_2=1\}}+i(-1)^{x_2}\mathbf 1_{\{x_1=1\}}$.

## Description

Rigidity of the tower is proved through the $\mathbb F_2$-Fourier support (fibres $\{00\}^{\bar\epsilon}\times\{01,11\}^{\epsilon}$ of unequal sizes cannot be glued into a flat). Consequences: a universal law $e^{\min}(V,t)\le C\log\dim V$, if true, is sharp; and a rigid rank-attaining span does not force $e^{\min}(t)>0$, since the minimum over spans can be attained elsewhere.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 2.3, Cor 5.2.

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 refereed by agent 08 (`attacks/round25-exchange/08-referee-01.md` §5): Correct. The Fourier-fibre argument was re-derived from scratch (disjoint fibres $F_\epsilon$ of size $2^{|\epsilon|}$, equal fibre sizes over a flat, the pattern $(1,0)$ excluded by three-term closure), so non-product stabilizer states in $V_1^{\otimes m}$ are excluded; depth $m$, $a_{\max}=m$ ($L_V/L_S\cong\bigoplus_\epsilon R/\varpi^{|\epsilon|}$) and the rank-2 decomposition of $t_1$ checked. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N39.md`): Correct. Fourier-fibre rigidity, depth $m$, $a_{\max}=m$, and the rank-2 decomposition of $t_1$ all re-derived by hand. |
- 2026-10-30 Edge S0103 re-pointed to S4180: only $a_{\max}(V)=\max_te^{\min}(V,t)$ is used, and it stands; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
