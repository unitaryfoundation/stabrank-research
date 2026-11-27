---
id: S32891
aliases: [S32891]
kind: theorem
title: random sign twist - |T| >= ceil(b/2) + (1/24) sum of 2^(-k_s) over the terms of T with two slices on the same support, for decompositions of psi_{3,b} over D(3,b)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0326, S0367, S0373, S32890]
related: [S0368, S0363]
proofs: [attacks/round52-first-rungs/04-adversary.md]
referees: [attacks/round52-first-rungs/08-referee-04.md]
superseded_by:
tags: [W-state, lower-bound, structure]
lean:
statement_sha: e15515b12b643243
---

## Statement

Let $T\subseteq\mathcal D(3,b)$ be a decomposition of $\psi_{3,b}$. For $s\in T$ and $p$ in the set $A_L(s)$ of $L$-parts of its support let $s_p=(\langle p|\otimes\mathbb 1)s$; these slices are stabilizer states on $R$ whose supports are cosets of one subspace $D_s\subseteq\mathbb F_2^R$, and $k_s=\dim D_s$. Let $T_Z$ be the set of $s\in T$ with $|A_L(s)|\ge2$ such that two distinct slices of $s$ have the same support. Then
$$|T|\ \ge\ \lceil b/2\rceil+\frac1{24}\sum_{s\in T_Z}2^{-k_s}.$$
The same holds for decompositions of every signing $\psi^{\mathsf B}_{3,b}$ of [[S32890]].

## Description

Uses the twist-invariance of [[S0367]] ([[S32890]]) instead of fighting it. If two slices $s_p$, $s_{p+d}$ of a term share a support then $s_{p+d}\propto Z^\zeta s_p$ with $\zeta$ unique modulo $D_s^\perp$; a uniformly random twist $D_{\mathsf B}$ multiplies the ratio by $Z^{\mathsf B^\top d}$, uniform, so with probability $2^{-k_s}$ the twisted term has two proportional slices, i.e. an $L$-local $X$-symmetry (it lies in $T_X$ of the twisted decomposition). Some $\mathsf B$ attains the mean, and inequality (ii) of [[S0367]]'s proof ($|T'|\ge\lceil b/2\rceil+|T'_X|/24$) applied to $D_{\mathsf B}T$ gives the bound. Consequence (anatomy, with line 01's Theorem A): if $\lambda(3)=\frac12$, then in every optimal decomposition all but $o(b)$ terms have Schmidt rank $4$ and either have their four slices on four distinct cosets of $D_s$ (X-entangled) or have $k_s\to\infty$; for each fixed $K$ at most $2^K o(b)$ terms have a shared slice support and $k_s\le K$. $X$-type twists cannot be averaged this way (a random $L$-controlled $X$-Pauli untwists a given direction with probability about $2^{-b}$).

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Lemma 1 (slice structure: slices are Pauli translates; two slices are proportional iff the term has an $L$-local symmetry with that $X$-part), Theorem 6, Corollary 7.

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
