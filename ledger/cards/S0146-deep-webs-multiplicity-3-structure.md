---
id: S0146
aliases: [S0146]
kind: proposition
title: structure of deep webs of multiplicity at most 3: exact 2-cover top level, same-flat pairs on level sets
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0053, S0241, S0110, S0140, S0142, S0144, S0145]
related: [S0055, S0147]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by: S0442
tags: [exact, 2-adic, class-theorem]
statement_sha: 21b5dc4ae2ad5554
---

## Statement

Let $W$ be a deep web ($t_W=\sum_Wb_ls_l$ integral, all $v(b_l)<0$, [[S0107]]) with multiplicity $\mu_W\le3$ and depth $e$. Then: (1) at every point of $\bigcup_WA_l$ exactly two pieces attain the minimal valuation and a third piece, if any, is strictly higher; (2) the deepest level $\{v(b_l)=-e\}$ is an exact $2$-cover of its support, so each of its flats is partitioned by its intersections with the others; (3) if $e\ge3$, a deepest-level pair sharing a point with no third piece has, at every shared point with a different phase ratio, a third piece of valuation exactly $-e+1$ or $-e+2$; (4) a $2$-component $\{l,l'\}$ of the $2$-cover has $A_l=A_{l'}$, its sum is $b_ls_l(1+c\rho)$ supported on a level set of the Clifford phase $\rho=\bar\tau_l\tau_{l'}$, and it is compressible ([[S0142]](b)) iff $\rho=\pm(-1)^q$ with that level set a flat ([[S0110]]); (5) if $\mu_W\le2$ then $e\le2$ ([[S0053]]).

## Description

Prop 2.7 of route 03, from [[S0144]] (parity) and [[S0145]] (flips). It is the complete local picture of the $K=3$ case: depth is built from same-flat rigid pairs whose sums live on non-flat quadric level sets, each covered exactly once by pieces two valuations higher, which stick out and must themselves be cancelled in pairs; this "quadric chain" is the residual for [[S0147]].

## Evidence

`attacks/round25-exchange/03-compression.md` §2.2, Prop 2.7 and Question 2.8.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §9: (1), (2), (3), (5) Correct; (4) Wrong. (i) Support: on $\mathbb F_2$, pieces $\mathbf 1,(-1)^x$ with coefficients $\varpi^{-2}(1,c)$, $c=-1+\varpi^3$: integral full-support sum. (ii) $\Rightarrow$: pieces $\mathbf 1,i^x$ with $(\varpi^{-1},-\varpi^{-1})$: sum $-i\delta_1$ is a stabilizer state although $\rho=i^x$ is not real. (iii) $\Leftarrow$ (route 02, S0383): deep chain with the coefficient of $P_L$ raised by 1: top pair has real ratio with flat level sets $X_L,Y_L$ but sum $(-1)^L((2^{1-L}+1)\mathbf 1_{X_L}+\mathbf 1_{Y_L})$, not proportional to a stabilizer state; also in the rank-attaining perturbed chain of S0383.

## History

- 2026-10-02 coordinator: dependency S0107 replaced by its corrected successor S0241 (S0107 deprecated by referee 08; parts (1)–(4) unchanged).

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 deprecated by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md), superseded by S0442 (item (4) corrected).
