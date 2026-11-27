---
id: S32981
aliases: [S32981]
kind: proposition
title: slice-dimension charge - sum over T_Z of 2^(-k_s) <= 23.2 e and sum over T of 2^(-k_s) <= 67.2 e for decompositions of psi_{3,b} over D(3,b), e = |T| - ceil(b/2); implies the random-twist bound S32891
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0326, S32800, S32801, S32802, S32891]
related: [S0367, S0368, S32898]
proofs: [attacks/round52-first-rungs/08-referee-04.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, structure]
lean:
statement_sha: 264c4eaa8a5e5c57
---

## Statement

Let $T\subseteq\mathcal D(3,b)$ be a decomposition of $\psi_{3,b}$, $e=|T|-\lceil b/2\rceil$, and let $k_s$ and $T_Z$ be as in [[S32891]]. Then
$$\sum_{s\in T_Z}2^{-k_s}\ \le\ \bigl(\tfrac{56}5+12\bigr)\,e,\qquad \sum_{s\in T}2^{-k_s}\ \le\ \tfrac{336}5\,e .$$
In particular, for every $K$ at most $2^K\cdot\frac{336}5\,e$ terms of $T$ have $k_s\le K$.

## Description

A referee observation on line 04's Theorem 6 ([[S32891]]: $\sum_{T_Z}2^{-k_s}\le24e$). That bound is implied, with constant $23.2$, by line 01's Theorem A ([[S32800]]: $5(|T|-t_4)\le56e$) and Proposition B ([[S32802]]).
- A full-support or $\{e_k,111\}$-support term with a Z-direction is $k$-aligned. Proposition B (i), whose functional $s_{e_k}+\omega Z^cs_{111}$ is the twisted $L$-local projection, charges it at $2^{-k_s-2}$ for each $k$.
- A term of $T_Z$ with $L$-support $\{e_i,e_j\}$ has Schmidt rank at most $2$ and is charged by Theorem A.

The second inequality uses $\tilde d_s\le k_s+2$ ([[S32801]], Lemma 3 (d)) in Proposition B (iii).

Consequence for the anatomy of a counterexample to $\lambda(3)>\frac12$. All but $o(b)$ terms of an optimal decomposition have $k_s>K$ for each fixed $K$, whatever their type, X-entangled included. This supersedes line 04's Corollary 7 and the use of [[S32898]] in that regime. The twist-averaging proof of [[S32891]] remains a valid independent proof of the weaker constant.

## Evidence

`attacks/round52-first-rungs/08-referee-04.md`, Section 1.3 (comparison) and Section 2, Proposition R1 (proof, including the part of Proposition B used). Line 01's Theorem A and Proposition B are found Correct in `attacks/round52-first-rungs/06-referee-01.md`.

## History

- 2026-11-21 created in round 52 by referee line 08 (review of line 04).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
