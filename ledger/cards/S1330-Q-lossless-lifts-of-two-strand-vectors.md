---
id: S1330
aliases: [S1330]
kind: question
title: Q - does a deep integral vector of a two-strand chain span (L = 3, M = 14) have a lossless 0/1 lift with one ancilla?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0662, S0663, S0381, S1320, S1321, S1329]
assumes: []
concludes: []
related: [S0925, S1322, S0426, S1326, S1327, S0921, S1060]
proofs: []
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [question, chain, contraction, lift, 0/1-target, round29]
lean:
statement_sha: f520b8e772570478
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with $L=3$ ($M=14$, $a_{\max}(V)=8$, [[S0663]]) and let $c\in L_V$ have $\chi(c)=14$ and $e^{\min}(c)=8$ (such $c$ exist, [[S0381]]). Is there a $0/1$ vector $\tilde t$ on $n+1$ qubits, a $\varphi_1\in\mu_4$ and lifts $\tilde s_l$ of the pieces from the menu of [[S1329]] with $\tilde t=\sum_l(\beta_l/\sigma_l)\tilde s_l$ and $\Phi_{(1,\varphi_1)}\tilde t=c$? More generally, with any number of ancillas?

## Description

A yes gives a $0/1$ target of rank $14$ all of whose rank-attaining spans have depth $\ge8>2\log_214$ ([[S1321]]), the first violation of the $2\log_2M$ law ([[S0426]]) for $0/1$ targets; a yes for every $L$ refutes [[S0925]] and [[S1322]]. Known: product lifts ($a,b\in V$) are lossy for $L\le3$ ([[S1326]]); one-ancilla lifts of $V_4$ are lossy at full depth ([[S1325]]); in a graph lift the two deepest pieces at a multiplicity-2 deep point share a slice ([[S1327]]), which suggests that the protrusion pairs of the chain cannot be separated and that the edge count of [[S1060]] survives the lift. Search plan: per piece the [[S1329]] options (one slice, hyperplane splits of the piece flat, $\sigma=2$ or $\sigma=1\pm i$ on the same flat, doubled-flat extensions), pruned by [[S1327]] at the 2-deep points, then meet in the middle over the $14$ pieces with the pointwise constraint $\tilde t\in\{0,1\}$; any hit must still be checked for $\chi(c)=14$, which genericity ([[S0380]]) does not certify for a specific $c$.

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Section 6, Hand-back items 7 and 8.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 9): well-posed, stays `stated`. A yes is automatically lossless ($14$ terms give $\chi(\tilde t)\le14$, and $\chi(\tilde t)\ge\chi(c)=14$), so [[S1321]] applies. Note: a weaker positive answer also matters for [[S0925]] (not for $A_{01}$): any $0/1$ $\tilde t$ in a $14$-dimensional lifted span with $\chi(\tilde t)=14$, even if $\chi(c)<14$, has a rank-attaining span of depth $\ge e^{\min}(V,c)$ by [[S1320]](2). Statement unchanged.
- 2026-10-10 round 29 route 47 (referee route 50): answered **no** for one ancilla, for every lift type, every $L$ and every $c\in V$ ([[S1543]]); and no with any number of ancillas for unit-scalar (graph) lifts ([[S1542]]) and for piece-basis product lifts ([[S1544]]) of vectors of depth $\ge2L+1$ ([[S1540]], [[S1541]]). Open only for mixed lifts with two or more ancillas ([[S1546]]), and for route 46's weaker variant ($\chi(\tilde t)=M$ with $\chi(c)<M$). Stays `stated` for that residual; [[S0925]] and [[S0627]] unchanged.
- 2026-10-10 see also [[S1680]]-[[S1684]] (round 30 route 04, refereed by route 19) for the two- and three-ancilla exclusions at L=1.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
