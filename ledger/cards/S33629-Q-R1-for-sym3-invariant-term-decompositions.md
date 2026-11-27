---
id: S33629
aliases: [S33629]
kind: question
title: class form of R1 - does every decomposition of W_3 (x) W_{3l} by Sym(3)^l-invariant stabilizer states have at least (1/2 + eps) 3l - C terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S33622, S33624, S33625, S33620, S0319, S0350]
proofs: []
referees: []
superseded_by:
tags: [W-state, symmetry, question, lower-bound]
lean:
statement_sha: d83e3eed8e20095f
---

## Statement

Are there $\varepsilon>0$ and $C$ such that for every $\ell$ and every partition of the last $3\ell$ qubits into $3$-sets $B_1,\dots,B_\ell$, every decomposition of $W_3\otimes W_{3\ell}$ into stabilizer states invariant under $\prod_i\mathrm{Sym}(B_i)$ has at least $(\frac12+\varepsilon)\cdot3\ell-C$ terms?

## Description

R1 restricted to the class of the block construction ([[S0319]]), whose terms are all $\mathrm{Sym}(3)^\ell$-invariant and which has slope $\frac56$. The class also contains optimal decompositions of $\psi_{3,3}$ and $\psi_{3,6}$. For $W_{3\ell}$ alone the class costs nothing extra, so a yes must use the factor $W_3$. By [[S33622]] the class rank equals the rank of $W_3\otimes\sum_i|e_i\rangle_\pi|e_i\rangle_\kappa$ over (stabilizer on $L,\pi$)$\otimes$(products of $|0\rangle,|0\rangle\pm|1\rangle$ on $\kappa$). Implied by [[S33624]] via the reduction S33625. A no would give a symmetric family of decompositions with slope $\frac12$, and with it $\lambda(3)=\frac12$.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Sections 33.3, 33.4.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
