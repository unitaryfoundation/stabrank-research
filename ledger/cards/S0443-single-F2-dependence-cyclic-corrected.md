---
id: S0443
aliases: [S0443]
kind: proposition
title: a deep web with a single extra F2-dependence has a cyclic lattice quotient; independent uniformly deep triangles have depth at most 2 (corrected)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0100, S0140]
related: [S0148, S0159, S0053, S0055]
proofs: [attacks/round26-towers/05-referee-r25-03.md]
referees: [attacks/round36-referee/referee-N96.md]
superseded_by:
tags: [exact, 2-adic, F2-dependence]
statement_sha: 68e8e84990c5b23c
---

## Statement

Let $W$ be a family of independent stabilizer pieces with evaluation matrix $E_W$, basis lattice $L_W=\sum_WRs_l$, integral lattice $L_{V_W}=V_W\cap R^{2^n}$ ($R=\mathbb Z[i]_{(1+i)}$, $\varpi=1+i$), and $\rho_2(W)=\mathrm{rank}_{\mathbb F_2}\{\mathbf 1_{A_l}\}_{l\in W}=|W|-1$. Then $L_{V_W}/L_W\cong R/\varpi^a$ with $a=\min_Xv(\det E_W[X,W])\ge1$, and every vector of $L_{V_W}$ has depth $\le a$ in the basis $W$. If moreover $t_W=\sum_Wb_ls_l$ is integral with all $v(b_l)<0$ and depth $e$, then the deepest level $\{l:v(b_l)=-e\}$ is the support of the unique $\mathbb F_2$-dependence among the $\mathbf 1_{A_l}$, and if all $v(b_l)$ are equal every point of $\mathbb F_2^n$ is covered an even number of times. For the triangle $A_1=F\sqcup(F+a)$, $A_2=F\sqcup(F+b)$, $A_3=(F+a)\sqcup(F+b)$ ($F$ a flat, $a,b,a+b\notin\mathrm{dir}F$): if units $g_1,g_2,g_3$ satisfy $\sum_jg_js_j\in\varpi^dR^{2^n}$ with $d\ge3$, then $s_1,s_2,s_3$ are linearly dependent; hence an independent uniformly deep web on a triangle has depth $\le2$.

## Description

Corrected successor of [[S0148]] (round 25 route 03, Prop 2.10, Ex 2.11). The statement drops S0148's false clause that the sum of an independent uniformly deep triangle "is a single stabilizer state". Counterexample: $F$ a point of $\mathbb F_2^2$, $a=e_1$, $b=e_2$, all phases $1$, coefficients $\varpi^{-2}$, sum $-i\mathbf 1_{\{00,10,01\}}$. The deep chain ([[S0055]]) has exactly one dependence and depth $2L$, so a single dependence allows unbounded depth for independent webs. Whether hereditary rigidity bounds uniformly deep single-dependence webs is [[S0159]].

## Evidence

`attacks/round26-towers/05-referee-r25-03.md` §11; `scripts/r26_05_counterexamples.py` Part D.

## History

- 2026-10-05 created in round 26 by route 05 (referee of round 25 route 03), superseding S0148.
- 2026-10-30 Edge S0103 re-pointed to S4180: only the Smith form and determinantal divisor are used, no Hadamard sum; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N96.md`): Correct. Smith form over the DVR gives the cyclic quotient; reduction mod $\varpi$ gives the dependence; triangle relations $\rho_{13}=-\rho_{12}\rho_{23}$ give the explicit dependence. |
- 2026-10-31 Per attacks/round36-referee/referee-N96.md, S0140 gives $V_W$; there is no rank-attainment hypothesis, and the Smith argument is direct.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
