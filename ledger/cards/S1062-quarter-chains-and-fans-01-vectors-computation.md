---
id: S1062
aliases: [S1062]
kind: computation
title: 0/1 vectors of quarter chains and of fans with doubly non-flat leaves - edge count verified; full-depth fan vectors not excluded by any local count (M = 6, 10, 22)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0920, S0924, S1060, S1061]
related: [S0921, S0922, S0925, S1063]
proofs: [attacks/round29-depth/23-zero-one-shallow.md, scripts/r29_23_quarter.py, scripts/r29_23_edge.py, scripts/r29_23_fan.py, scripts/r29_23_dp.py]
referees: [attacks/round29-depth/30-referee-23.md]
superseded_by:
tags: [chain, 0/1-target, computation, exact, round29]
lean:
statement_sha: 667ea01fbddd0d17
---

## Statement

(a) Two-strand chains with quarter steps (child flat of codimension $2$, non-flat complement) at every level $\ge1$, the random instances of `scripts/r29_23_quarter.py 5 1 2 4 1 rand` ($L=1$, $M=6$, four spans) and `7 2 2 3 1 rand` ($L=2$, $M=10$, three spans): all have $a_{\max}=2L+2$; in each $L=1$ span and in one $L=2$ span some $0/1$ vectors of full depth have the blockwise bound of [[S0924]] equal to $M$; in every span every $0/1$ vector has an explicit decomposition with $\le\beta_0+E+\Lambda=2L+3$ stabilizer states (the one of [[S1060]], verified exactly). (b) Two-strand chains with spine levels $0,\dots,L-1$ and a fan of $s$ leaves per strand on which $u'_b=e_b(-1)^{\ell_1\ell_2+\ell_3}$ (neither level set flat), built by `scripts/r29_23_fan.py`: at $(L,s)=(1,1)$ ($M=6$, $6$ qubits; `r29_23_dp.py 5 1 2 1 3 7 h`, three spans, $a_{\max}=4$) and $(1,2)$ ($M=10$, $7$ qubits; `6 1 2 2 6 3 h`, four spans, $a_{\max}=4$ in three of them) there are $0/1$ vectors with $e^{\min}(V,t)=4=a_{\max}$ for which neither the blockwise-plus-family bound of [[S0924]] nor the optimal edge scheme of [[S1061]] is below $M$; at $(L,s)=(2,4)$ ($M=22$, $10$ qubits, $a_{\max}=6$; `8 2 2 4 16 29 h`) in $11$ of $15$ spans the enumeration of [[S0924]] finds $256$ to $1024$ vectors with $e^{\min}(V,t)=6$ for which neither bound is below $M$, and in the other $4$ every vector found has a bound $\le21$.

## Description

Exact $e^{\min}(V,t)$ by Smith forms (`r29_02_chain.emin_list` through `r29_16_zo.analyse`); the upper bounds are explicit decompositions (rank tests in floating point on at most $6$ cell coordinates, as in [[S0924]]). (a) shows that route 16's blockwise count does not extend to non-affine steps while [[S1060]] does. (b) is the obstruction of [[S1063]]: the bounds are upper bounds on $\chi$, so "not excluded" means only that no known decomposition has fewer than $M$ terms; $\chi(t)$ itself is not computed. All depths seen are $\le2\log_2M$. The enumeration at $M=22$ is route 16's floating meet-in-the-middle search (every hit confirmed exactly, completeness not certified, as in [[S0924]]), so its counts are counts of vectors found. The $M=6$ and $M=10$ parts were reproduced by independent exact code (round 29 route 30: exact enumeration of all $0/1$ atom patterns, same counts, $|\Sigma(V)|$ and $a_{\max}$; an explicit $M=6$ fan with $q_0=x_0x_1+x_2$ in which $\Sigma(V)$ is the piece basis and the vector $\mathbf 1_{G_0\times0}-\mathbf 1_{F_2\times0}+\mathbf 1_{Y_1\times1}+\mathbf 1_{Y_2\times1}$ has depth $4$ and blockwise bound $6$). Statement (a) is about these instances only: degenerate quarter chains can have $a_{\max}=0$.

## Evidence

- `uv run --with numpy python scripts/r29_23_quarter.py 5 1 2 4 1 rand`, `... 7 2 2 3 1 rand`; `scripts/r29_23_pat.py 5 1 2 1 0 rand`.
- `uv run --with numpy python scripts/r29_23_edge.py quarter 5 1 2 3 1`, `... quarter 7 2 2 3 1`, `... half 5 2 2 3 2` ($0$ failures).
- `uv run --with numpy python scripts/r29_23_dp.py 5 1 2 1 3 7 h`, `... 6 1 2 2 6 3 h`; watchdog run `scripts/r29_23_dp.py 8 2 2 4 16 29 h`, log `attacks/round29-depth/logs/r29_23_dp_L2s4.log`; patterns `scripts/r29_23_diag.py 8 2 2 4 13 0 h 8`.

## History

- 2026-10-10 created in round 29 by route 23.
- 2026-10-10 refereed Correct after fixes by round 29 route 30 (`attacks/round29-depth/30-referee-23.md` Section 3): $M=6,10$ runs reproduced with independent exact code (`scripts/r29_30_run.py`, `scripts/r29_30_adapt.py`), the $M=22$ log read. Fixes before first build: the Statement names the instances (old text in the referee file, Section 7; it read "$a_{\max}=2L+2$" as a property of all quarter chains, and the not-excluded clause did not cover $(1,1)$, $(1,2)$); $(1,2)$ has one span with $a_{\max}=2$; Description: enumeration caveat; `uses` + S0101; scripts in `proofs`. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
