---
id: S0383
aliases: [S0383]
kind: proposition
title: perturbed deep chain - rank-attaining decompositions of depth 2L with 2L deep pieces and multiplicity 3 (but e_min 0)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0055, S0380, S0141, S0108]
related: [S0171, S0172, S0147, S0208, S0143, S0146]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: [attacks/round37-referee/referee-R08.md]
superseded_by:
tags: [exact, 2-adic, counterexample, exchange]
statement_sha: 75643079824f70d6
---

## Statement

For every $L\ge1$ there is an integral vector $t$ with $\chi(t)=2L+1$ and a rank-attaining (hence hereditarily rigid) decomposition $t=\sum_lb_ls_l$ into the $2L+1$ pieces $P_0,P_t,Q_t$ of the deep chain ([[S0055]]) with presented depth exactly $2L$, deep web $\{l:v(b_l)<0\}=\{P_t,Q_t:1\le t\le L\}$ of size $2L$, and multiplicity at most $3$; its deep web is a hereditarily rigid deep web of multiplicity $\le3$ and depth $2L$. For this $t$, $e^{\min}(t)=0$.

## Description

Take $t=\mathbf 1_{H_0}+\sum_lk_ls_l$ with integral $k$ from [[S0380]]: coefficients $1+k_0$, $2^{-t}+k_{P_t}$, $2^{-t}+k_{Q_t}$. This refutes the literal (presented-depth) forms of [[S0171]] ($e=2L>2\log_2(2L)$ for $L\ge3$) and [[S0147]], and answers the literal [[S0172]] with "yes" ($2L<2^L$). It says nothing against the $e^{\min}$ (exchange-stable) forms: $V$ is the unique rank-attaining span of $t$ and $L_S(V)=L_V$ ([[S0108]]), so $e^{\min}(t)=0$. The exchange-stable tower law is equivalent to $A(M)\le2\log_2M$ ([[S0384]]). Also shows that [[S0146]](4) ("pair sum supported on a level set; compressible iff the level set is a flat") fails as stated: the top pair has a flat level set but a full-support rank-2 sum.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §2, Proposition 2.1 and Corollary 2.2.

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R08.md`): Correct. Prop 10.7 rechecked by hand; S0380 (1)-(3) with $b=(1,2^{-t},2^{-t})$ gives every clause; $V$ is the block-constant functions, so $L_S(V)=L_V$ and $e^{\min}(t)=0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
