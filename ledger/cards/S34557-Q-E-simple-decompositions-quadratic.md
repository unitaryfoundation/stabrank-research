---
id: S34557
aliases: [S34557]
kind: question
title: E-simple class - must every decomposition of D^n_3 in which each point of weight 7, 11, 15, ... lies in at most two supports have at least c n^2 terms?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S34552, S34550, S34553, S34555, S34131, S34132, S33565, S0312, S33563]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, open]
lean:
statement_sha: 1a3d4ea81aacf819
---

## Statement

Let $E_n=\{x\in\mathbb F_2^n:|x|\equiv3\pmod4,\ |x|\ge7\}$. Is there $c>0$ such that for all large $n$, every finite set $T$ of stabilizer states with $\delta_{n,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ and $|\{s\in T:x\in\operatorname{supp}s\}|\le2$ for every $x\in E_n$ has $|T|\ge cn^2$?

## Description

The natural class "essential junk cancels only through relations of size two". By the mod-4 barrier [[S34132]] only cancellation on $E_n$ has lower-bound power, and in this class it is pairwise; by [[S34552]] every pair of terms whose supports meet in a flat of dimension $\ge14$ and dot rank $\ge6$ is then aligned or sieve-aligned on the whole intersection, two terms through a common weight-$3$ point whose face flats meet in dimension $\ge6$ cancel there, at most two terms of dimension $\ge\frac{n+9}2$ pass through any weight-$3$ point, and $\sum(2^{\dim-2}-t_3)\le2|E_n|$ over covering terms. A positive answer is W$_\epsilon$-strength (indeed quadratic) for this class.

Both known mechanisms leave the class: the sieve pair of the [[S0312]] tile adds on $|x|\equiv3$ and needs a third term at its point of weight $7$, and a large set of odd Hamming halves ([[S33563]]) has $\mathbf 1\in E_n$ in all $n-2$ supports. I know no decomposition in the class with $o(n^3)$ terms; the construction "the term $\mathbf 1_{\rm odd}$ with its essential junk removed by partners" costs about $n^4$ by the obvious partners (flats $\{x_S=\mathbf 1_S\}$, $|S|=4$), and an $O(n^4)$ bound on the number of weight-$7$ points of an odd flat avoiding weight $3$ would make it $\Omega(n^3)$ (SKETCH in the route file). The answer does not follow from [[S34553]]: E-simple partners need not be pieces of one term.

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Sections 1.3 and 2.

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
