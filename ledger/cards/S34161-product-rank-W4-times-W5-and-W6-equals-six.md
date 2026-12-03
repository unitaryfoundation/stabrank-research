---
id: S34161
aliases: [S34161]
kind: theorem
title: P_0(4,5) = P_0(4,6) = 6 - product decompositions of W_4 (x) W_5 and W_4 (x) W_6 need six terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33590, S33594, S33866, S34160]
related: [S33869, S33870, S0339, S0324, S33596]
proofs: [attacks/round52-first-rungs/49-referee-41.md, attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/53-referee-S34160.md]
superseded_by:
tags: [W-state, product-class, exact-values, lower-bound]
lean:
statement_sha: 11a206c846949677
---

## Statement

With $P_0(a,b)$ the least number of products $u\otimes v$ of stabilizer states on $a$ and $b$ qubits whose span contains $W_a\otimes W_b$ ([[S33590]]): $P_0(4,5)=6$ and $P_0(4,6)=6$.

## Description

Answers [[S33869]] yes, unconditionally; supersedes the conditional [[S33870]] (whose `assumes` had the wrong polarity).

The proof combines three results:
- [[S33866]] (a) gives $P_0\ge5$;
- [[S33866]] (b) shows that a $5$-term product decomposition at $b\in\{5,6\}$ would yield five stabilizer states in general position in a $3$-dimensional subspace of $\mathcal O_4$ through $W_4$, which [[S34160]] excludes;
- [[S33866]] (c) gives the upper bound $6$.

Bearing:
- The product class satisfies [[S0339]] with equality at the open cell $(4,6)$ ($ab/4=6$). It is strict at $(4,5)$ ($6>5$).
- $\gamma(4,5)$ and $\gamma(4,6)$ themselves stay in $\{5,6\}$ ([[S0324]]). A $5$-term decomposition there must have an entangled term.
- It says nothing about the slope $\lambda_0(4)$ beyond $\lambda_0(4)\le1$ from $P_0(4,6)\le6$.

## Evidence

`attacks/round52-first-rungs/49-referee-41.md`, Section 4.3 (Corollary); `attacks/round52-first-rungs/41-product-milestone.md`, Proposition 6.

## History

- 2026-11-22 created in round 52 (wave 4) by referee line 49; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/53-referee-S34160.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 the full stabilizer rank equals the product rank at $(4,5)$: $\gamma(4,5)=6=P_0(4,5)$ ([[S43980]]).
