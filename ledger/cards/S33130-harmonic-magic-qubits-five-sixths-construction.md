---
id: S33130
aliases: [S33130]
kind: theorem
title: harmonic magic qubits - if phi = X + Z with X, Z, X - Z stabilizer multiples then chi(phi tensor W_3l) <= 2l + ceil(l/2); exactly two Clifford classes, Bloch (4,0,3)/5 and (2,2,1)/3
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0319, S33120]
related: [S32892, S33126, S32894]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, upper-bound, magic-qubit, construction]
lean:
statement_sha: 91cdcc60397da0f9
---

## Statement

Let $\phi=X+Z$ where $X$, $Z$, $X-Z$ are nonzero multiples of single-qubit stabilizer states and $\phi$ is not a stabilizer state. Then $\chi(\phi\otimes W_3)=3$ and
$$\phi\otimes W_{3l}=\sum_{j=1}^l\bigl(X\otimes u_{B_j}+Z\otimes w_{B_j}\bigr)-(X-Z)\otimes\sum_{j=1}^l|f_{B_j}\rangle,$$
with $u_B,w_B,f_B$ as in [[S0319]], so $\chi(\phi\otimes W_{3l})\le2l+\lceil l/2\rceil$. Up to single-qubit Clifford unitaries such $\phi$ form exactly two classes, with Bloch vectors $\frac15(4,0,3)$ (containing $|0\rangle+2|1\rangle$) and $\frac13(2,2,1)$ (containing $|0\rangle+(1+i)|1\rangle$).

## Description

Line 13 of round 52, Proposition 4' and Corollary 4 (d). On a block $u_B=\delta_B+f_B$, $w_B=\delta_B-f_B$, so the $\delta_B$-coefficient is $X+Z=\phi$ and the $f_B$-coefficient cancels; the junk is one stabilizer qubit vector times $l$ points, rank $\lceil l/2\rceil$. The lower bound $3$ is [[S33120]] (4). The condition says $[\phi]$ is the harmonic conjugate of the stabilizer point $[X-Z]$ with respect to $[X],[Z]$; octahedral symmetry leaves two classes (an edge of the octahedron and one of the four other vertices, up to the edge's half-turn). The first class is the projected block decomposition of [[S32892]]; the second is new and has the same slope $\frac56$. So the $\frac56$ upper bound on the magic-qubit slope is known only for these two classes; for other non-stabilizer $\phi$ (e.g. the $T$ state) nothing below $2\lceil b/2\rceil$ is known, and a uniform lower bound ([[S33126]]) can give at most slope $\frac56$.

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.4.

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
