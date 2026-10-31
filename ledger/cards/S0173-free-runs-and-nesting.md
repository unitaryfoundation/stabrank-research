---
id: S0173
aliases: [S0173]
kind: proposition
title: two mechanisms of depth: free runs are bounded by the lattice gap of the class (first order), nesting adds extra dependences
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0053, S0160, S0161, S0164, S0165]
related: [S0103, S0107, S4213]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: [attacks/round28-amax/05-referee-r25-04.md]
superseded_by: S4213
tags: [exact, 2-adic, Smith, barrier]
statement_sha: cca81d2c9af47efb
---

## Statement

For a minimal-depth solution of the off-$U$ system with classes $J_j$, $W_j$ and carries $c_j$ ([[S0164]]), multiplicity $K$ off $U$: (1) if the levels $j+1,\dots,j+r$ are free ($J_{j+1}=\dots=J_{j+r}=\emptyset$) then $j+1+r\le a_{\max}(E_{W_j})\le\min_Y\sum_{y\in Y}\log_2\mu_{W_j}(y)\le|W_j|\log_2K$ over row bases $Y$ of $E_{W_j}$; in particular $e^*\le|W_{e^*-1}|\log_2K$ and a single-class tower of height $e^*$ has $h(J_0)\ge e^*$. (2) Every nonempty class $J_j$ with $j\ge1$ is a new extra $\mathbb F_2$-dependence between the carry $c_{j-1}\notin\Gamma_0$ and the pieces of $J_j$ ($\bar c_{j-1}=\sum_{J_j}\mathbf 1_{A_h\setminus U}$), and the number of nonempty classes is at least $e^*$ divided by the longest free run plus one.

## Description

Every bound of the form $\sum a_i\le v(\det)\le\sum\log_2\mu$ is linear in the number of pieces and holds for all independent families, so Smith patterns cannot distinguish cheap from expensive decompositions (the linear horizon of the user's unrefereed `stabrank_research/paper/twoadic-note.tex`: every $\pm1$ $N\times N$ matrix has $v_2(\det)\ge N-1$). The only superlinear input is the closure cost of $U$ ([[S0054]]). The deep chain is pure nesting (classes of size 2, free runs of length 1); the quadric Hadamard towers are pure free runs.

Referee note (round 28 route 05): $a_{\max}(E_W)$ denotes the largest elementary divisor exponent of the off-$U$ column sub-matrix $E_W$ (Smith form over $R$); it coincides with [[S0103]]'s $a_{\max}$ of the span when $W$ is a lattice-maximal basis on the full cube. The free-run bound uses that $J_0$ is extra ([[S0162]]), which is where minimality of the depth enters. (2) is [[S0162]] applied to the augmented system $[c_{j-1}\,|\,E]$ with target $t_X$, whose minimal depth is $e^*-j$.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 4.1.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N62.md`, under this card.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 refereed Correct (after fixes: the symbol $a_{\max}(E_W)$ defined above), round 28 route 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N62.md`): Wrong. No upper range on levels or classes: (2) fails at $j=e^*$ ($n=3$, $k=1$); (1) fails for free levels at or above $e^*$ ($n=2$, $k=1$). Both hold for levels below $e^*$. |
- 2026-10-31 Refuted: no upper range on levels; counterexamples in attacks/round36-referee/referee-N62.md; successor S4213, see attacks/round36-referee/Y5-report.md.
