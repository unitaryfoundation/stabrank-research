---
id: S35212
aliases: [S35212]
kind: theorem
title: reduction - PG below 3/2 (N(K) <= C_0 K^beta with beta < 3/2) implies chi(D^n_3) >= n^(2+eps), hence S0622 at k = 3 and the goal S0023
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S34740, S0623]
assumes: [S35211]
concludes: [S0622]
related: [S34739, S0023, S34556]
proofs: [attacks/round52-first-rungs/74-pg-goal-chain.md]
referees: [attacks/auto-S35212-referee-pg-goal-chain/referees.md#01-referee-s35212-a, attacks/auto-S35212-referee-pg-goal-chain/referees.md#02-referee-s35212-b]
superseded_by:
tags: [Dicke, third-layer, T-state, reduction, goal-chain]
lean:
statement_sha: 5a2f464fcfa8faff
---

## Statement

If $N(K)\le C_0K^\beta$ for all $K\ge1$, with $N$ as in [[S35211]] and some $\beta<\frac32$, then for every $\epsilon$ with $0<\epsilon<\frac3\beta-2$ one has $\chi(D^n_3)\ge n^{2+\epsilon}$ for all large $n$. Hence [[S0622]] holds with $k=3$, and by [[S0623]] $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\frac3\beta-2$ and all large $m$, the exact form of [[S0023]].

## Description

[[S34740]] gives $\chi(D^n_3)\ge(\binom n3/C_0)^{1/\beta}$; with $\binom n3\ge n^3/12$ and $\frac3\beta>2$ this exceeds $n^{2+\epsilon}$ for large $n$. Then [[S0623]] transfers the bound to $T$. A corollary of two refereed cards, written down so that the chain from round 52 to the goal is visible.

## Evidence

`attacks/round52-first-rungs/74-pg-goal-chain.md`, Section 1.

## History

- 2026-11-22 created by the coordinator. A corollary of the refereed S34740 and S0623; no independent referee yet.
- 2026-12-02 agent B (pull request 63): two independent fresh-context referees (`attacks/auto-S35212-referee-pg-goal-chain/referees.md#01-referee-s35212-a`, `attacks/auto-S35212-referee-pg-goal-chain/referees.md#02-referee-s35212-b`), given the Statement, the proof file and the cards used: both Correct. Re-derived: an optimal decomposition of $\delta_{n,3}$ counts towards $N(\chi(D^n_3))$, so $\binom n3\le C_0\chi^\beta$; $\binom n3\ge n^3/12$ for $n\ge6$; the strict $\epsilon<3/\beta-2$ absorbs the constant; [[S0623]] at $k=3$ loses only a factor $4^{-(2+\epsilon)}$ (re-derived from S0302 and monotonicity), so every $\epsilon'<3/\beta-2$ is reached. Notes: the hypothesis forces $1\le\beta<3/2$ and $C_0\ge1$ (since $N(K)\ge K$), which the inversion needs; the proof file defines $N$ via S34739, word for word the same as [[S35211]]. Status set to refereed.
