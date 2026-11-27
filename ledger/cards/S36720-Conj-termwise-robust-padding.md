---
id: S36720
aliases: [S36720]
kind: conjecture
title: termwise robust padding - every split-reduced decomposition of W_a (x) W_b refines termwise, at most C pieces per term, so that after a q-random restriction and any split reduction no term of dimension at least C log2(2K/eta) is R5-free on its support, with probability above 1 - eta
status: stated
priority: parked
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0004, S36514]
assumes: []
concludes: []
related: [S36515, S36721, S36512, S36513, S35822, S0338, S0339, S1125]
proofs: []
referees: []
superseded_by:
tags: [restriction, padding, adversary, open, second-layer, W-state]
lean:
statement_sha: f4ba446e7d540568
---

## Statement

Call a decomposition *split-reduced* if every hyperplane pair of its terms (in the sense of [[S36514]]) is a pair of halves, and call a *split reduction* of a decomposition any decomposition obtained from it by applying the rewriting steps of [[S36514]](c), in any order, until none applies. Call a term $s$ of a decomposition $S$ *R5-free on its support* if no $s'\in S\setminus\{s\}$ with $A_{s'}\cap A_s\ne\emptyset$ admits a Hermitian Pauli operator $Q$ with $Qs=s$, $Qs'=s'$ and $X$-part of weight $\ge3$. Conjecture: there is a constant $C\ge1$ such that for all $a,b\ge1$, all $q,\eta\in(0,1)$ and every split-reduced decomposition $W_a\otimes W_b=\sum_{t\in T}c_tt$ with $|T|=K$, there are sets $\mathcal P_t$ of at most $C$ stabilizer states and nonzero coefficients $e_{t,p}$ with $\sum_{p\in\mathcal P_t}e_{t,p}\,p=c_tt$ for every $t\in T$, such that the merged union $T^\flat$ of the $\mathcal P_t$ (proportional pieces combined, zero classes dropped) is split-reduced and, for the random set $R$ containing each qubit independently with probability $1-q$, with probability greater than $1-\eta$ every split reduction of the merged restriction of $T^\flat$ to $x_R=0$ has no term of support dimension $\ge C\log_2(2K/\eta)$ that is R5-free on its support.

## Description

Replaces [[S36515]] (round 55 line 02's RIP), which lets the padded decomposition be arbitrary and is therefore implied by the open bound [[S0339]] through the trivial decomposition into $ab$ basis states ([[S36721]]); it also fixed the probability at $\frac12$ and left the order of split reduction open. Here the padding must refine $T$ term by term, so a term whose restriction is lonely must be repaired locally by boundedly many pieces, and the trivial decomposition is not available.

Use (proved in the referee file): if S36720 holds and every split-reduced decomposition of $W_a\otimes W_b$ with at most $N$ terms has, with probability at least $\eta$ under the $q$-random restriction, some split reduction of its restriction containing an R5-free-on-support term of dimension $\ge D\ge C\log_2(2N/\eta)$, then $\gamma(a,b)>N/C$. So "restrict, split-reduce, find a lonely term" for all split-reduced decompositions would be the lower bound itself up to the factor $C$, exactly as [[S36513]] shows for the version without split reduction, and a random-restriction mechanism would have to use optimality. A counterexample would exhibit a split-reduced decomposition with a term whose restricted loneliness no bounded local padding can hide, the structure such a mechanism could exploit; it gives no bound by itself. Not a restatement: no lower or upper bound on $\gamma$ is known to imply it or to follow from it or its negation. Evidence for: the twin padding [[S36512]] is a termwise padding with $C=2$ and failure $4K^22^{-D_0}$, but its twins are hyperplane pairs and are undone by split reduction ([[S36514]]); against: same-support two-term pads are always hyperplane pairs, and two-term pads of coordinate-type terms by larger supports collapse under restriction ([[S36514]], Consequence (iii) of the route file). Pads with three or more pieces and no hyperplane pairs are the open case.

## Evidence

`attacks/round55-beyond-linear/08-referee-02.md`, Section 1.7 (Problems 1-3, repair, and the proof of the use above); `attacks/round55-beyond-linear/02-random-restrictions.md`, Sections 1.4, 1.5 and 2.

## History

- 2026-11-22 created in round 55 by the referee of line 02 (file 08), replacing S36515. If adopted, set `superseded_by: S36720` on S36515.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
