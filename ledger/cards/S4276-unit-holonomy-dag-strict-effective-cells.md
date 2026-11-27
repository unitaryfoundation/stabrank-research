---
id: S4276
aliases: [S4276]
kind: theorem
title: Unit-holonomy DAG for phantom-reduced step digraphs with strict effective cells
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S2204, S2500, S3721, S4274, S4275]
assumes: []
concludes: []
related: [S3526, S0925, S2505]
proofs: [attacks/round36-referee/referee-N74.md]
referees: [attacks/round36-referee/referee-N118.md]
superseded_by:
tags: [step-digraph, dag, unit-holonomy, phantom-collapsible, 01-depth, round36]
lean:
statement_sha: 2ef831391578fd1b
---

## Statement

Let $t=\sum_{l=1}^Mc_ls_l\in\{0,1\}^{2^n}$ be a stabilizer decomposition that is phantom-collapsible above shell $2$ (`S4274`), with a reduction $T^*$ fixed on each realised cell, and $H_{>2}=\{l:e_l>2\}$.

An **effective 2-cell** is a realised cell $\Omega_T$ with pairwise disjoint pairs $P_q\subseteq T$, $\sum_{l\in P_q}c_ls_l=0$ on $\Omega_T$, such that $T\setminus\bigsqcup_qP_q=\{a,b\}$ with $a,b\in H_{>2}$. Let $C_1,\dots,C_K$ be the connected components of the graph on $H_{>2}$ whose edges are these pairs $\{a,b\}$.

A **phantom-reduced $(2+1)$ 3-cell** is a realised cell $\Omega_b$ for which the terms of depth $>2$ of $T^*$ are exactly three pieces $l_1,l_2,l_3\in[M]$, with $e_{l_1}=e_{l_2}>e_{l_3}$. Define $G^{\mathrm{red}}_{\mathrm{step}}$ on $\{C_1,\dots,C_K\}$ by a directed edge $C_p\to C_q$ for every such cell with $l_1,l_2\in C_p$, $l_3\in C_q$. Then:

1. **(Uniform depth and unit holonomy):** Every $C_p$ has a single depth $e(C_p)>2$, and every cycle of effective 2-cells inside $C_p$ has holonomy $+1$.
2. **(Strict DAG):** Every edge $C_p\to C_q$ satisfies $e(C_p)-e(C_q)\in\{1,2\}$, and $G^{\mathrm{red}}_{\mathrm{step}}$ has no directed cycle.

## Description

Corrected form of [[S3526]], which round 36 graded Gap (referee N74). "Phantom-reduced hypergraph" and "effective 2-cell" were undefined there, and the step bound cited deprecated S2506 and refuted S3523. The one change is to fix the strict reading. On a looser reading the root is false: in the chain $L=2$ the cell $\{B^0_a,u'^1_a,B^1_a\}$ has depths $(4,4,2)$ with two pieces above shell $2$; if that counted as an effective 2-cell, it and the 2-cell on $N^1_a$ would form a cycle of holonomy $-1$. Links through a collapsed effective piece are excluded: the three pieces must be pieces of $[M]$, since the depth of a collapsed term is not $e_l$.

Proof (referee N74, S3526, notes 1 and 2). On an effective 2-cell, [[S3721]] leaves $c_as_a+c_bs_b=t$ on $\Omega_T$. [[S2500]] gives $e_a=e_b$, so depth is uniform on $C_p$. The pair is a tight link of [[S4275]](1), so $u_as_a+u_bs_b=0$ on the cell and cycles have holonomy $+1$.

For clause 2 put $w_l=c_l/u_l$. On a link, $t=(w_a-w_b)u_as_a$, so $w_a-w_b\in R$; along a path in $C_p$, $w_{l_1}-w_{l_2}\in R$. At $x\in\Omega_b$ the terms of $T^*$ other than $l_1,l_2,l_3$ have depth at most $2$, so
$$w_{l_1}\big(u_{l_1}s_{l_1}+u_{l_2}s_{l_2}\big)(x)+c_{l_3}s_{l_3}(x)\in\varpi^{-2}R.$$
As $e_{l_3}>2$, the bracket is non-zero. A non-zero sum of two elements of $\mu_4$ has valuation $1$ or $2$, so $e(C_p)-e_{l_3}\in\{1,2\}$. Since $e$ strictly decreases along every edge, there is no directed cycle.

The phantom-collapsible hypothesis only supplies the setting of $T^*$; the proof does not use the bound of $3$. Rank 1 of the 3-cell is not needed. Referee N74's route remark stands: S2506 alone gives only the existence of a step, and the gap bound here comes from $l_1,l_2\in C_p$.

## Evidence

- `attacks/round36-referee/referee-N74.md`, S3526: "Clauses that stand" and notes 1 to 5.

## History

- 2026-10-31 created in round 36 by agent Y11 as the corrected form of S3526.
- 2026-10-31 Created by Y11 as the corrected form of S3526. attacks/round36-referee/Y11-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N118.md`): Correct. Tie and tight link on each effective 2-cell; $w_a-w_b\in R$ along paths; the bracket is non-zero of valuation $1$ or $2$, so the gap is $1$ or $2$ and depth strictly decreases. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
