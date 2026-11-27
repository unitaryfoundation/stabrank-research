---
id: S37340
aliases: [S37340]
kind: lemma
title: meeting lemma - in an optimal decomposition of h at most chi(h) - chi(h 1_F) terms miss an affine subspace F; if the restriction keeps the rank, every term meets F
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001]
assumes: []
concludes: []
related: [S37341, S37062, S37200, S0030]
proofs: [attacks/round56-milestone/03-canonical-choice.md]
referees: [attacks/round56-milestone/07-referee-03.md]
superseded_by:
tags: [restriction, structure, optimal-decomposition]
lean:
statement_sha: 0a26bfe15259f6a1
---

## Statement

Let $h\ne0$ be a vector on $n$ qubits, $F\subseteq\mathbb F_2^n$ an affine subspace, and $\sum_{u\in T}c_uu=h$ an optimal decomposition ($|T|=\chi(h)$). Then at most $\chi(h)-\chi(h\mathbf 1_F)$ terms $u\in T$ satisfy $A_u\cap F=\emptyset$. In particular, if $\chi(h\mathbf 1_F)=\chi(h)$, every term of every optimal decomposition of $h$ meets $F$.

## Description

$\mathbf 1_F$ is a product of projectors $\frac12(I\pm Z_\ell)$, which map stabilizer states to stabilizer states or to $0$, and $u\mathbf 1_F=0$ iff $A_u\cap F=\emptyset$; so $h\mathbf 1_F$ is a sum of the restrictions of the meeting terms. A constraint on every term of every optimal decomposition at once, with no profile hypothesis. Used in S37341 to cut down the optimal decompositions of the petal vector $h_3$. Not norm-based.

## Evidence

`attacks/round56-milestone/03-canonical-choice.md`, Section 1.1 (Lemma 1).

## History

- 2026-11-23 created in round 56 by line 03.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
