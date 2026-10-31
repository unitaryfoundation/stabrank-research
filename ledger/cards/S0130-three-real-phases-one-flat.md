---
id: S0130
aliases: [S0130]
kind: theorem
title: three real quadratic phases on one flat: rigid iff pairwise rigid when all four joint level cells are nonempty
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0110, S0120, S0122, S0136]
related: [S0127, S0135]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md]
superseded_by: S4194
tags: [exact, rigid, rank-3, single-flat]
statement_sha: a9ae51546f65fa3a
---

## Statement

Let $s_1=\mathbf 1_A$, $s_2=(-1)^{q_2}\mathbf 1_A$, $s_3=(-1)^{q_3}\mathbf 1_A$ be independent with $q_2,q_3$ quadratic on the flat $A$, and $C_{\epsilon\eta}=\{x\in A:q_2(x)=\epsilon,\ q_3(x)=\eta\}$. (1) If all four cells are nonempty, $V=\mathrm{span}(s_1,s_2,s_3)$ is rigid iff its three pairs are rigid, i.e. iff none of $q_2,q_3,q_2+q_3$ or their complements is affine or a product of two affine functions; in particular no fourth full-support stabilizer state, real or $\mathbb Z_4$-twisted, lies in the span of three real phases with nonempty cells. (2) If a cell is empty, exactly three are nonempty, $V$ is the space of all cell-constant functions on $A$, and $V$ is rigid iff the only cell-constant stabilizer states are $s_1,s_2,s_3$.

## Description

Complete rank-$3$ rigidity criterion for real phases on one flat. Proof: a full combination is cell-constant with values $v_{\epsilon\eta}=c_1+(-1)^\epsilon c_2+(-1)^\eta c_3$ and $v_{00}+v_{11}=v_{01}+v_{10}$; if its support is all of $A$ the $\mu_4$-flatness of the four values forces some $c_j=0$; if the support is a proper flat, exactly one cell is a zero cell and must be a hyperplane of $A$, which makes $q_2+\epsilon$ a product of two affine functions, i.e. a non-rigid pair ([[S0110]]). Consistent with the user's unrefereed classical result that three distinct real phases are independent (stabrank_research/paper/squaring-note.tex): the extra rays always live on lower-dimensional flats.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Thm 2.5, Remark 2.3.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N39.md`, under this card.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`; exhaustive check of all 1953 triples on $\mathbb F_2^3$ in `scripts/r28_04_chain_atoms.py`, zero mismatches).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N39.md`): Wrong. "No fourth full-support state" fails: $i^{x_1}=\frac{1+i}2+\frac{1-i}2(-1)^{x_1}$ lies in the span of $1,(-1)^{x_1},(-1)^{x_2}$ on $\mathbb F_2^2$. The iff and (2) stand. |
- 2026-10-30 Referee N39: the full-support clause fails, $i^{x_1}$ lies in the span of $1,(-1)^{x_1},(-1)^{x_2}$ on $\mathbb F_2^2$. The iff and (2) stand in S4194. attacks/round36-referee/Y3-report.md.
