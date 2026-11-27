---
id: S0163
aliases: [S0163]
kind: proposition
title: digits 0, 1, 2 of a unit lift of an F2-dependence: odd cover, affine sub-flats, pairwise intersections plus quadric level sets
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0160]
related: [S0107]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md, attacks/round36-referee/referee-N62.md]
superseded_by:
tags: [exact, 2-adic, F2-dependence, reed-muller]
statement_sha: 64a52960679f6bfa
---

## Statement

Let $D$ be an $\mathbb F_2$-dependence of high pieces (dimension $>T$) with unit lift $u_D=\sum_Dg_hs_h$, $\tau_h=i^{\lambda_h}(-1)^{q_h}$ on $A_h$ ($\lambda_h$ affine, $q_h$ quadratic), $g_h\equiv1+\varpi\beta_h+\varpi^2\gamma_h\pmod{\varpi^3}$, $c(x)=\#\{h\in D:x\in A_h\}$. Put $\epsilon_h=\lambda_h+\beta_h$ and $Q_h=q_h+\lambda_h+\gamma_h+\beta_h\lambda_h$. Then for every $x$ with $c(x)$ even,
$u_D(x)\equiv\varpi\,O^1_D(x)+\varpi^2\big(\tbinom{c(x)}2+\sum_{h\ni x}Q_h(x)\big)\pmod{\varpi^3}$ with $O^1_D=\sum_{h\in D}\mathbf 1_{A_h\cap\{\epsilon_h=1\}}$ over $\mathbb F_2$. Hence: digit 0 is $\mathbf 1_{O_D}$, in $\mathrm{RM}(n-T-1,n)$ and supported in $U$, so $O_D=\emptyset$ or $|O_D|\ge2^{T+1}$; digit 1 is $O^1_D$, a sum of flats of dimension $\ge T$, in $\mathrm{RM}(n-T,n)$; digit 2 is $\sum_{h<h'}\mathbf 1_{A_h\cap A_{h'}}+\sum_hQ_h\mathbf 1_{A_h}$ on $\{c\ \text{even},\ O^1_D=0\}$, in $\mathrm{RM}(\max(n-d_2(D),n-T+1),n)$ with $d_2(D)$ the least dimension of a nonempty pairwise intersection, and no Reed-Muller bound holds beyond.

## Description

Makes Prop 10.11 of route 10 explicit for one dependence and pushes it to digit 2: no carry passes from digit 1 to digit 2 (because $2\varpi\equiv0$ mod $\varpi^3$), and the quadratic parts of the Clifford phases enter exactly at digit 2 as level-set indicators. The deep chain's top pair has $O_D=O^1_D=\emptyset$ and digit 2 equal to $\mathbf 1_{X_L}$.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Props 2.1-2.2.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 refereed Correct, round 28 route 05 (digit identity re-derived and machine-checked, `scripts/r28_05_checks.py` check A, 4902 points, 0 violations).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N62.md`): Minor. Digit formula and Reed-Muller orders re-derived and tested on $\mu_4$ pairs. "No bound beyond" has no proof in the pointer; repaired by an explicit pair, as a statement about the displayed polynomial. |
- 2026-10-31 Per attacks/round36-referee/referee-N62.md, S0053 is never invoked, since Prop 10.11 is compared with and not used.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
