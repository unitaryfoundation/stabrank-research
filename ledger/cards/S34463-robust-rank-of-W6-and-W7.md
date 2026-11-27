---
id: S34463
aliases: [S34463]
kind: theorem
title: chi^(2)(W_6) = 5 and chi^(2)(W_7) = 6; robust excess D(b) = 2 for b = 4,...,7
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33862, S34460, S34462, S34464]
related: [S0319, S34467]
proofs: [attacks/round52-first-rungs/59-robust-rank-W.md]
referees: [attacks/round52-first-rungs/67-referee-59.md]
superseded_by:
tags: [W-state, robust-rank, exact-values, upper-bound]
lean:
statement_sha: d6556b3c907240bf
---

## Statement

$\chi^{(2)}(W_6)=5$ and $\chi^{(2)}(W_7)=6$. With $u_g=\mathbf 1_{E^{(g)}}+\delta_{p_g}$, $w_g=\mathbf 1_{E^{(g)}}-\delta_{p_g}$ on the triples $\{1,2,3\},\{4,5,6\}$ ($p_g$ the sum of the triple), optimal families are $\{u_1,w_1,u_2,w_2,\delta_{p_1}+\delta_{p_2}\}$ for $W_6$ and $\{u_1,w_1,u_2,w_2,\delta_{e_7}+\delta_{p_1},\delta_{e_7}+\delta_{p_2}\}$ for $W_7$.

## Description

Line 59, Corollary 3 (c), Example of 1.3, Theorem 10. Lower bounds from [[S34462]]. The $W_6$ family is the $R$-side of the product decomposition behind [[S0319]] at $\gamma(3,6)\le5$. The $W_7$ family is new: the anchor $e_7$ is joined to both exported points, and every member can be avoided (for instance, avoiding $w_1$: $\mathbf 1_{E_7}=u_1-\frac12u_2+\frac32w_2-(\delta_{e_7}+\delta_{p_1})+2(\delta_{e_7}+\delta_{p_2})$). So $D(b)=2$ for $4\le b\le7$; $D(8)\in\{2,3\}$ is the question [[S34467]].

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Sections 1.1, 1.3, 1.5.

## History

- 2026-11-22 created in round 52 by line 59; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/67-referee-59.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
