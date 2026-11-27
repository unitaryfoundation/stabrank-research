---
id: S0166
aliases: [S0166]
kind: proposition
title: an extra dependence that is a valuation class is replaceable iff its carry has rank below the class size; the deep chain is replaceable at every level
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0055, S0160, S0164, S4212]
related: [S0208, S0205]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md]
superseded_by:
tags: [exact, 2-adic, exchange, deep-chain]
statement_sha: 34758f3e86c37913
---

## Statement

Let $D$ be an extra $\mathbb F_2$-dependence which is the top class $J_0$ of a decomposition with unit lift $u_D=\sum_Dg_hs_h$ given by its coefficients. Then the sub-web $D$ can be replaced by fewer pieces (so the decomposition is not rank-attaining) iff $\chi(u_D)<|D|$; the same holds for every class $W_j$ with carry $c_j$. Replaceability is a property of the lift, not of the dependence. For the deep chain of [[S0055]] the classes are the pairs $\{P_t,Q_t\}$ at level $2(L-t)$ and $\{P_0\}$ at level $2L$; every carry is a flat indicator $\pm\mathbf 1_{X_t}$ up to a unit, of rank $1<|W_j|$, so the chain is replaceable already at its top pair ($u=2(-1)^L\mathbf 1_{X_L}$).

## Description

The precise form in which an extra $\mathbb F_2$-dependence certifies replaceability. The chain exclusion coincides with route 06's $Z^{c_0}$-invariance ([[S0208]]) and with the pair exchange along the halving Pauli $Z^{a_L}$ ([[S0205]]): a same-flat pair with equal coefficients and real affine ratio lands on one half.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Props 3.2-3.3.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 refereed Correct, round 28 route 05 (chain carries recomputed from Prop 10.7's cover table).
- 2026-10-31 Edge S0165 re-pointed to S4212: only part (2) is used, unchanged; see attacks/round36-referee/Y5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
