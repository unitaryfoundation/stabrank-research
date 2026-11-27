---
id: S33121
aliases: [S33121]
kind: theorem
title: every decomposition T of W_3 tensor W_b has sum over T of 2^(-dim of R-support) <= 6(|T| - ceil(b/2)); over D(3,b), sum of 2^(-k_s) <= 24(|T| - ceil(b/2))
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0326, S32891, S32892, S33120]
related: [S32802, S32981, S32800]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, lower-bound, second-layer]
lean:
statement_sha: c1aa1d74f6f3fe8b
---

## Statement

Let $T$ be a finite family of stabilizer states on $L\cup R$, $|L|=3$, $|R|=b$, with $\psi_{3,b}=W_3\otimes W_b\in\operatorname{span}T$, and put $e=|T|-\lceil b/2\rceil$. For $s\in T$ let $\tilde d_s$ be the dimension of the projection of $\operatorname{supp}s$ to $\mathbb F_2^R$. Then $\sum_{s\in T}2^{-\tilde d_s}\le6e$. If moreover $T\subseteq\mathcal D(3,b)$ and $k_s$ is the slice dimension of [[S32891]], then $\sum_{s\in T}2^{-k_s}\le24e$.

## Description

Line 13 of round 52, Corollary 5. The map $M=(\langle+|_1\otimes\langle1|_3)V\Pi$ on $L$ of [[S32892]] sends $\psi_{3,b}$ to $(|0\rangle+2|1\rangle)\otimes W_b$, acts on $L$ only (so $R$-supports do not grow), and maps stabilizer states to stabilizer states or $0$. Apply [[S33120]] (2) to the image family; the at most $e-e'$ terms killed by $M$ contribute at most $1$ each, and $6e'+(e-e')\le6e$. Over $\mathcal D(3,b)$ the support lies over the plane of odd $L$-strings, so $\tilde d_s\le k_s+2$.

Improves [[S32981]] (b), $\sum_T2^{-k_s}\le\frac{336}5e$, to $24e$, and [[S32802]] (iii), $\sum_{T_4}2^{-\tilde d_s}\le14e$ over Schmidt-rank-4 terms only, to $6e$ over all terms. It does not replace [[S32800]], which charges Schmidt-rank-$\le2$ terms at a dimension-free rate. With it, any lower bound $\sum2^{-\dim}\ge\eta b$ for near-optimal decompositions of $W_b$ (the row $\langle e_1|_L$) gives $\lambda(3)\ge\frac12+\min(\epsilon,\eta/48)$; the route through the magic qubit ([[S33127]]) gives $\eta/12$.

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.5.

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
