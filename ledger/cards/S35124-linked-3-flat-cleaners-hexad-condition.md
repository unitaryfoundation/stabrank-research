---
id: S35124
aliases: [S35124]
kind: theorem
title: linked 3-flat cleaner designs force a zero-sum hexad of blocks at every link; impossible for k=2 (6-sets meeting in at most one point)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34762]
related: [S34761, S34764, S35120, S35122]
proofs: [attacks/round52-first-rungs/numerics/NC4-third-layer-upper.md]
referees: [attacks/round52-first-rungs/numerics/NC4-referee.md]
superseded_by:
tags: [Dicke, layer-constant, tiling, obstruction]
lean:
statement_sha: c8cc2fd8e56fad98
---

## Statement

Let $\Gamma$ be a 4-regular graph and $\lambda_e\in\mathbb F_2^n$ ($e\in E(\Gamma)$) with blocks $\mathbf 1_{B_{t,e}}=\sum_{e'\ni t,\,e'\ne e}\lambda_{e'}$ (the linked 3-flat cleaner scheme of line 69, Section 1.5 item 4). Then for every edge $ts$ the six blocks $B_{t,e}$ ($e\ni t$, $e\ne ts$) and $B_{s,e}$ ($e\ni s$, $e\ne ts$) have indicator vectors summing to $0$. Consequently no such scheme exists with all blocks 6-sets meeting pairwise in at most one point.

## Description

Both sums equal $\lambda_{ts}$: at a vertex $t$ with edges $e_1,\dots,e_4$, $\sum_i\mathbf 1_{B_{t,e_i}}=4\Sigma_t+\Sigma_t=\Sigma_t$ with $\Sigma_t=\sum_i\lambda_{e_i}$, and $\mathbf 1_{B_{t,e}}=\Sigma_t+\lambda_e$, so $\lambda_e=\sum_{e'\ne e}\mathbf 1_{B_{t,e'}}$ from either end. For 6-sets meeting in at most one point a zero-sum 6-family is impossible: every coordinate lies in an even number $r_c\ge2$ of the six sets, $\sum r_c=36$, so $\sum\binom{r_c}2\ge18$, but $\sum\binom{r_c}2=\sum_{a<b}|B_a\cap B_b|\le15$. So the $k=2$ analogue of the $\frac{140}9$ ceiling (which would give $c^*_2\le\frac3{20}$) is out of reach for this scheme. For $k=3$ (7-sets meeting in at most two points) zero-sum hexads exist (S34761), so the condition is necessary, not prohibitive; a (non-exhaustive) annealing search over coordinate multisets on $K_5$, $K_{2,2,2}$, $C_7(1,2)$, $C_8(1,2)$, $K_{4,4}$ found no design (OPEN).

## Evidence

`numerics/NC4-third-layer-upper.md` Section 2.4; search `numerics/nc4_design.py`, logs `numerics/logs/nc4_dcfg1.log`, `nc4_dcfg2.log`.

## History

- 2026-11-22 created in round 52 by numerics task NC4.
- 2026-11-22 referee NC4R (`attacks/round52-first-rungs/numerics/NC4-referee.md`): Correct. The identity and the $k=2$ count were checked by hand, and the formalisation matches line 69, Section 1.5 item 4. The $k=3$ search claims nothing and was not checked.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC4-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
