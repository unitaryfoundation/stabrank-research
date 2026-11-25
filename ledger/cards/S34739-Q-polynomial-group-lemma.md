---
id: S34739
aliases: [S34739]
kind: question
title: PG(beta) - is N(K), the largest number of weight-3 points on which a K-term combination of stabilizer states vanishing on the weights 7, 11, ... can be nonzero, at most C_0 K^beta for some beta < 3?
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S34730, S34740, S34736, S33281, S0351, S35211, S40443]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by: S40443
tags: [Dicke, third-layer, junk, open, support-rank]
lean:
statement_sha: f1d64cb9e80af1c4
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$. Let $N(K)$ be the supremum, over all $n$, all sets $G$ of at most $K$ stabilizer states on $n$ qubits, and all coefficients with $\sum_{s\in G}c_ss=0$ on $E_n$, of the number of weight-3 points where $\sum_sc_ss\ne0$. Is there $\beta<3$ and $C_0$ with $N(K)\le C_0K^\beta$ for all $K$? In particular, is $N(K)\le C_0K^{3/2}$?

## Description

The polynomial group lemma: the general problem written in the language of cancelling groups. An $M$-decomposition of $\delta_{n,3}$ is itself one cancelling group of $|T|$ terms, nonzero on all $\binom n3$ triples. So PG$(\beta)$ gives $\chi(D^n_3)\ge(\binom n3/C_0)^{1/\beta}$ ([[S34740]]); $\beta=\frac32$ is the quadratic third layer. Conversely, $\chi_M(n)\le C_1n^a$ gives $N(K)\ge cK^{3/a}$. So PG$(\beta)$ with $\beta<3$ is itself a superlinear lower bound, for the support version (functions vanishing on $E_n$ and nonzero on prescribed triples).

Known: $N(K)\ge20K$ ($K$ six-set blocks); $N(1)\le26$; and $N(K)\le72\cdot2^KK^{3K}$ ([[S34730]]). That bound is finite for every $K$, which makes bounded-relation-size classes cubic ([[S34731]]), but at $K=|T|$ it yields only $|T|\log|T|\gtrsim\log n$. A polynomial bound needs an idea beyond the degree (Reed-Muller) argument.

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.6.

Primary question ($\beta < 3$) positively settled in Round 62 by [[S40443]] (`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, refereed in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`): $N(K) \le K^{75/32 + o(1)}$ (NORM-BASED). The secondary $\beta = 3/2$ question remains open in [[S35211]].

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`).
- 2026-11-25 primary question ($\beta < 3$) positively settled in round 62 by [[S40443]] (`04-referee-02.md`); deprecated in favour of S40443 (secondary $3/2$ clause stays open in [[S35211]]).
