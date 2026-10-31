---
id: S0208
aliases: [S0208]
kind: proposition
title: the deep chain is Z^(c_0)-invariant with vanishing minus-projection, hence excluded from rank-attaining decompositions
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0041, S0055, S0200, S0201, S0203, S0204]
related: [S0057, S0056]
proofs: [attacks/round25-exchange/06-projections.md]
referees: [attacks/round26-towers/06-referee-r25-06.md]
superseded_by: S4222
tags: [exact, 2-adic, exchange, barrier]
statement_sha: d41be9ac835342ef
---

## Statement

For the deep chain of [[S0055]] (pieces $P_0,P_t,Q_t$, $1\le t\le L$, sum $w=\mathbf 1_{H_0}$, depth $2L$): all pieces except $P_0$ lie in $\{c_0=1\}$; $\Pi_{+Z^{c_0}}$ kills the $2L$ decorating pieces and halves $P_0$ to $\mathbf 1_{H_0}$; the chain span $V_W$ is $Z^{c_0}$-invariant with $\dim\Pi_+V_W=1$ and $\dim\Pi_-V_W=2L$ while $\Pi_-w=0$; $Z^{c_0}$ is the unique $Z$-type Pauli killing all $2L$ decorating pieces. Consequently no rank-attaining decomposition contains the chain (or any decoration in the sense of Prop 10.7 consequence 3) as a sub-web.

## Description

Answer to task (d) of route 06: the projection method detects the deep chain structurally, through the invariance of its span under the hyperplane $Z$-Pauli of its base (one restriction collapses it to a single piece, the other side exhibits $2L$ independent restricted pieces summing to zero), not numerically (the killed-count bound alone gives only $\chi(\Pi_+t)\le M-2L$). Decorations are also charged by the coordinate-forcing bound [[S0206]] ($\approx L^2$ per chain).

## Evidence

`attacks/round25-exchange/06-projections.md` Props 5.1, 5.2.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N58.md`, under this card.

## History

- 2026-10-02 created in round 25 by agent 06.
- 2026-10-06 coordinator review (round 26 close): referee pointer corrected to the merged file `06-referee-r25-06.md` (the A/B/C parts were concatenated into it). Note: that referee report was produced with sub-agents, against the brief; treat as a lighter referee.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N58.md`): Wrong. Uniqueness clause false: $c_L\equiv0$ on every piece, so $Z^{c_0}Z^{c_L}$ also kills all $2L$ decorating pieces. Other clauses stand; exclusion needs only $\chi(\mathbf 1_{H_0})=1<2L+1$. |
- 2026-10-31 Uniqueness of $Z^{c_0}$ false, $Z^{c_0}Z^{c_L}$ also kills: attacks/round36-referee/referee-N58.md. The rest stands in S4222; see attacks/round36-referee/Y6-report.md.
