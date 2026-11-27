---
id: S35211
aliases: [S35211]
kind: question
title: PG below 3/2 - is N(K), the largest number of weight-3 points on which a K-term combination of stabilizer states vanishing on the weights 7, 11, ... can be nonzero, at most C_0 K^beta for some beta < 3/2?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S34739, S34740, S34730, S34820, S34255, S0622]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, open, support-rank, goal-chain]
lean:
statement_sha: c906b64bf5b2624a
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$. Let $N(K)$ be the supremum, over all $n$, all sets $G$ of at most $K$ stabilizer states on $n$ qubits, and all coefficients with $\sum_{s\in G}c_ss=0$ on $E_n$, of the number of points of weight $3$ where $\sum_sc_ss\ne0$. Are there $\beta<\frac32$ and $C_0$ with $N(K)\le C_0K^\beta$ for all $K\ge1$?

## Description

The goal-level form of the polynomial group lemma [[S34739]], which asks for $\beta<3$. A yes gives $\chi(D^n_3)\ge cn^{3/\beta}$ with $\frac3\beta>2$, hence [[S0622]] at $k=3$ and the goal [[S0023]] ([[S35212]]). Known: $N(K)\ge20K$; constructions with $\chi_M(n)\le C_1n^a$ give $N(K)\ge cK^{3/a}$, so the cubic records allow every $\beta\ge1$; the proved upper bound $N(K)\le72\cdot2^KK^{3K}$ ([[S34730]]) is super-polynomial. A proof cannot use only generic $k$-term uncertainty on flats: its polynomial form [[S34255]] would force an exponential full-support rank of a point (`attacks/round52-first-rungs/74-pg-goal-chain.md`, Section 2).

## Evidence

`attacks/round52-first-rungs/74-pg-goal-chain.md`.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **partial**: k-partite degree bucketing plus Theorem CC (S37384) proves N(K) <= K^(75/32 + o(1)) ([[S40443]], settling [[S34739]]), while [[S40524]] shows single-Pauli R5 support-rank induction stays at beta_3 >= 12/7 > 3/2 even with a polylogarithmic Lemma Q threshold.

## History

- 2026-11-22 created by the coordinator while choosing round 53, so that the chain from round 52 to the goal shows in FRONTIER. Priority high: it is the only open card of round 52 with a chain to S0023.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
