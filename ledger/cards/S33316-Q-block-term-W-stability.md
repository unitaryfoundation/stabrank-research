---
id: S33316
aliases: [S33316]
kind: question
title: block-term W-stability - in a decomposition of W_m by m/2 block terms on odd cosets O_C, do linearly many blocks have bounded size
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33314]
related: [S32865, S33317]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: 8cab85599f342787
---

## Statement

Let $m$ be even and $W_m=\sum_{j=1}^{m/2}c_j\theta_j\,i^{q_j}\mathbf 1_{O_{C_j}}$, where $C_j\subseteq[m]$, $|C_j|\ge2$, $O_{C}=\{x:\operatorname{supp}x\subseteq C,\ |x|\text{ odd}\}$ and $q_j$ is a $\mathbb Z_4$-valued quadratic function on $O_{C_j}$ vanishing on $\{e_i:i\in C_j\}$. Are there absolute $\beta>0$ and $w$ with $|C_j|\le w$ for at least $\beta m$ indices $j$? (Weaker: is $\max_j|C_j|$ bounded by an absolute constant?)

## Description

By [[S33314]] this is the case $K=0$ of [[S32865]] for optimal decompositions all of whose terms have direction spaces spanned by vectors of weight at most $2$, the class containing the pairings and the $W_4$-blocks (block sizes $2$ and $4$). A negative answer needs full-support cancellations on large blocks: the terms on one common block $C$ form a decomposition of $W_{|C|}$ by full-support terms of $O_C$, which exists with $|C|/2$ terms at $|C|=4$, is unknown for $|C|\ge5$, and is impossible by symmetric terms for $|C|\ge5$ (route file, Section 2). Overlapping blocks must cancel each other on odd points of weight $\ge3$.

## Evidence

`attacks/round52-first-rungs/16-w-stability-local-counting.md`, Section 2.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 16.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
