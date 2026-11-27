---
id: S35354
aliases: [S35354]
kind: question
title: activity hypothesis AH_2 - do weight-2 vectors have near-optimal decompositions whose terms meet on average at most |T|^gamma coordinates of a vertex cover, for some gamma < 1?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35340]
assumes: []
concludes: []
related: [S35347, S35355, S35357, S32940, S34132]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, support-rank, ladder, open, normal-form]
lean:
statement_sha: 24ba2e7b3ec918c8
---

## Statement

For a stabilizer state $s$ on $n$ qubits let $\mathrm{act}(s)=\{j:\langle1|_js\ne0\}$ (the coordinates on which its support is not constantly $0$). Are there $C$ and $\gamma<1$ such that every nonzero $g$ supported on $\{x:|x|=2\}$ has a decomposition $g=\sum_{s\in T}c_ss$ into stabilizer states with $|T|\le C\chi(g)$, together with a set $C_g$ of coordinates meeting every point of $\mathrm{supp}\,g$, such that $\sum_{s\in T}|\mathrm{act}(s)\cap C_g|\le C\,|T|^{1+\gamma}$?

## Description

The input an induction from layer 1 to layer 2 needs ([[S35355]]): with it, $|\mathrm{supp}\,g|\le2\sum_{j\in C_g}K_j\le2C|T|^{1+\gamma}$, so PG$_2(1+\gamma)$ ([[S35356]]) and the milestone [[S1125]]. The trivial bound is $\gamma=1$ ($|C_g|\le6\chi(g)$ by [[S35357]]), which is the projection-separation rung. Local decompositions (bounded activity) have $\gamma=0$ and lose nothing; the hypothesis can fail only through many terms whose flats spread over many cover coordinates, i.e. high-dimensional terms with large junk, the regime of the round-52 wall ([[S32940]]); the mod-4 sieve terms of [[S34132]] are the model. If $c^*_2>0$, then $\delta_{n,2}$ itself satisfies the inequality with $\gamma=\frac12$ ($|\mathrm{act}(s)|\le n\le C|T|^{1/2}$), so Dicke vectors are not where it can fail. Layer-3 form (with $T_2$ in place of $T_1$): exponents $\gamma_2+\gamma_3<\frac12$ would give [[S35211]]. Sufficient only, not necessary.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.6 (Proposition 1.11) and Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **stalled**: although its target PG_2 ([[S35347]]) is now proved directly via [[S40442]], the proof does not yield low-activity normal forms for general weight-2 vectors of large vertex cover, where heavy junk points can make low-dimension terms active on Omega(K) cover vertices.

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
