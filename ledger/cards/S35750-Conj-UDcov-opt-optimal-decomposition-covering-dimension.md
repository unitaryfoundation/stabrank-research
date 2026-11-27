---
id: S35750
aliases: [S35750]
kind: conjecture
title: UDcov-opt - some optimal decomposition of D^n_3 covers every triple by a term of support dimension at most C chi^gamma (non-degenerate form of S35657)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35657, S35656, S35658, S35751, S35752, S35614, S35651, S33281]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, dimension, normal-form, open]
lean:
statement_sha: 48d1f09d793a4a5f
---

## Statement

UDcov$^{\rm opt}(\gamma,C)$: there is $n_0$ such that for every $n\ge n_0$ there is a set $T$ of $\chi(D^n_3)$ pairwise non-proportional stabilizer states with odd-weight supports and $\delta_{n,3}=\sum_{|x|=3}|x\rangle=\sum_{t\in T}c_tt$ (all $c_t\ne0$), such that every point $y$ of weight $3$ lies in the support of some $t\in T$ with $\dim\mathrm{supp}\,t\le C\,\chi(D^n_3)^\gamma$.

## Description

Corrected form of the existential covering target [[S35657]] of line 13. S35657 allows $|T|\le C\chi(D^n_3)$, and then low-dimensional padding (add $\lambda_F(\mathbf 1_F-\mathbf 1_{F\cap\{x_i=0\}}-\mathbf 1_{F\cap\{x_i=1\}})$ for a covering design of flats $F$ of dimension $\le C\chi^\gamma$) makes it equivalent to its own consequence $\chi(D^n_3)\ge cn^{3/(1+3\gamma)}$ ([[S35751]]). With $|T|=\chi(D^n_3)$ no zero sub-combination can be added, so this form is a genuine structural statement about optimal decompositions. Requiring odd supports costs nothing: odd projection of an optimal decomposition is optimal and only lowers dimensions.

Implied by [[S35656]] (apply it to an optimal odd decomposition) and by "every optimal decomposition satisfies [[S35651]]". It implies S35657 with constant $\max(C,1)$, hence by [[S35658]] $\chi(D^n_3)\ge c\,n^{3/(1+3\gamma)}$, which is [[S33281]] for $\gamma<\frac23$. No lower bound on $\chi(D^n_3)$ is known to imply it. Compare line 12's [[S35614]] (all covering terms of some near-optimal decomposition low), which low-dimensional padding also cannot trivialise.

## Evidence

`attacks/round53-pg/16-referee-13.md`, Section 1 (verdict on S35657).

## History

- 2026-11-22 created in round 53 by referee line 16 (review of line 13), replacing the degenerate form S35657.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
