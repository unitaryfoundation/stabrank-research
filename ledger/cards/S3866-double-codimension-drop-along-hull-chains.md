---
id: S3866
aliases: [S3866]
kind: lemma
title: double codimension drop along chains of cell hulls
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S4156]
related: [S2983, S3387]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-41]
referees: [attacks/round36-referee/referee-N93.md]
superseded_by:
tags: [project-b, hull-chains, codim-2]
statement_sha: e707a196526333a3
---

## Statement

In the setting of [[S3760]], let $T_1\subsetneq T_2\subsetneq\dots\subsetneq T_{s+1}\subseteq H$ with $s\ge1$, and let $F_1\supseteq F_2\supseteq\dots\supseteq F_{s+1}\ne\emptyset$ be affine flats such that for $1\le j\le s$, $F_j=\mathrm{aff}_{\mathbb F_2}(E_j)$ for some nonempty $E_j\subseteq\Omega_{T_j}^\circ$, and $F_{j+1}\subseteq F_j\cap A_{T_{j+1}}$. Then $\dim F_{j+1}\le\dim F_j-2$ for $1\le j\le s$, hence $\dim F_{s+1}\le\dim F_1-2s$.

## Description

Route 35 Theorem 4.1(2). Successor of S2983(2), which R11 checked. The hypotheses are the route's: $F_{s+1}$ need not be a hull.

Proof. Pick $l\in T_{j+1}\setminus T_j$. Then $\emptyset\ne F_{j+1}\subseteq F_j\cap A_l$, and $E_j\cap A_l=\emptyset$ because $E_j\subseteq\Omega_{T_j}^\circ$ and $l\notin T_j$. [[S2842]](2) gives $\mathrm{codim}_{F_j}(F_j\cap A_l)\ge2$.

S3387 is the one card that cites S2983 by clause, and the clause is this one.

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 4.1(2), proof line 264.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2983(2).
- 2026-10-30 Uses S2842(2) with $E_j$ off the layer, which S4156(2) covers as written; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N93.md`): Correct. $E_j$ misses $A_l$ for $l\in T_{j+1}\setminus T_j$, $F_j\cap A_l\ne\emptyset$, so S4156(2) gives codimension $\ge2$ at each step; sum over $j$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
