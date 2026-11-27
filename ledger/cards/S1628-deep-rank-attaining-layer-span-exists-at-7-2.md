---
id: S1628
aliases: [S1628]
kind: proposition
title: at (7,2) a rank-attaining span of 1_{Lambda_2} with e_min(V,t) >= 3 exists unconditionally (depth >= 3 if chi = 5, the depth-4 span of S1144 if chi = 6); none at n = 5, 6
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0328, S0371, S0721, S0722, S1144, S1181]
assumes: []
concludes: []
related: [S0727, S0726, S1180, S1626, S1625, S0183]
proofs: [attacks/round30-structure/01-bounded-depth.md]
referees: [attacks/round30-structure/10-referee-01.md]
superseded_by:
tags: [Dicke, 2-adic, exchange, exact-values]
statement_sha: d00e24cdbfe5689a
---

## Statement

On $\mathbb F_2^7$ there is a rank-attaining stabilizer-spanned $V\ni\mathbf 1_{\Lambda_2}$ with $e^{\min}(V,\mathbf 1_{\Lambda_2})\ge3$. On $\mathbb F_2^5$ and $\mathbb F_2^6$ every rank-attaining span of $\mathbf 1_{\Lambda_2}$ has $e^{\min}(V,\mathbf 1_{\Lambda_2})=2$.

## Description

Proof: $\chi(D^7_2)\in\{5,6\}$ ([[S0328]], [[S0371]]). If $\chi=5$, every rank-attaining span has $e^{\min}\ge3$ ([[S1181]]). If $\chi=6$, the six-piece span of [[S1144]] on seven qubits has dimension $6$ and $e^{\min}=4$, so it is rank-attaining. At $n=5,6$ the optimal decomposition is unique ([[S0371]]); every stabilizer basis of a rank-attaining span is an optimal decomposition, so the rank-attaining span is unique, and its depth is $2$ ([[S0721]], [[S0722]]).

Reading for [[S0727]]: its first question is about $e^{\min}(\mathbf 1_{\Lambda_k})$, the minimum over rank-attaining spans, and stays open at $(7,2)$ (it is $2$ iff $\chi(D^7_2)=6$, S1181). The maximum over rank-attaining spans is $\ge3$ at $(7,2)$ in either case; $(7,2)$ is the first cell of the second layer where it exceeds $2$ (for $n\le6$ every cell has $\chi\le3$, hence $a_{\max}\le2$ by [[S0183]]; the cell $(7,1)$, $\chi(W_7)=4$, is not covered). The $n=5$ and $n=7$ deep decompositions of S1144 are real with a single-flat character family as top class and nothing at the $\varpi$-levels $1$ to $3$; the level relations through level $3$ are homogeneous and trivial for them, and the target appears at level $4$ as cell plus corrections ([[S1625]]).

## Evidence

`attacks/round30-structure/01-bounded-depth.md` Proposition 5.1 and the check in Section 5.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct after fix by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): both cases at $(7,2)$ and the uniqueness argument at $n=5,6$ re-derived. Description fix: "the first cell where it exceeds $2$" restricted to the second layer (the cell $(7,1)$ is not covered by any ledger result). Statement unchanged. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
