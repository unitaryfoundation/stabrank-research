---
id: S33400
aliases: [S33400]
kind: proposition
title: exact rank of gamma delta_0 + 1_{E_n} for every gamma - ceil(n/2), floor(n/2)+1 on the fourth roots of unity, ceil(n/2)+1 otherwise
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0031, S33310]
related: [S0311, S33311, S33401]
proofs: [attacks/round52-first-rungs/24-referee-16.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, exact-values]
lean:
statement_sha: 1107744cfdde2f9a
---

## Statement

For $n\ge0$ and $\gamma\in\mathbb C$ let $\psi_{n,\gamma}=\gamma\delta_0+\mathbf 1_{E_n}$ on $n$ qubits ($E_n$ the weight-one strings). Then $\chi(\psi_{n,\gamma})=\lceil n/2\rceil$ if $\gamma=0$, $\chi(\psi_{n,\gamma})=\lfloor n/2\rfloor+1$ if $\gamma\in\{\pm1,\pm i\}$, and $\chi(\psi_{n,\gamma})=\lceil n/2\rceil+1$ if $\gamma\notin\{0,\pm1,\pm i\}$.

## Description

Sharpens [[S33310]], whose bound $\lfloor n/2\rfloor+1$ is attained only on the fourth roots of unity (pair the origin with $e_1$). For other nonzero $\gamma$ and odd $n$ the rank is one larger: the trivial decomposition ($\delta_0$ plus an optimal decomposition of $W_n$) is optimal. Proof: induction with the projection-separation lemma [[S0031]] in the computational Lagrangian, as in [[S33310]]; in the branch $\bar a=0$ the new origin coefficient $\gamma+\epsilon\theta$ cannot vanish because $\gamma\notin\{\pm1,\pm i\}$, so [[S33310]] applies, and the other branches keep $\gamma$ and use the induction. Base $n=1$: $\gamma|0\rangle+|1\rangle$ is a stabilizer multiple iff $\gamma\in\{\pm1,\pm i\}$. Consequence: block contractions of $W_m$ with $\langle\beta|W_B\rangle/\overline{\beta(0)}\notin\{0,\pm1,\pm i\}$ lose one term less than [[S33311]] says ([[S33401]]).

## Evidence

`attacks/round52-first-rungs/24-referee-16.md`, Section 3.2 (proof and checks at $n=1,3$).

## History

- 2026-11-21 created in round 52 (wave 2b) by referee line 24, as a fix to [[S33310]] and [[S33311]].
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
