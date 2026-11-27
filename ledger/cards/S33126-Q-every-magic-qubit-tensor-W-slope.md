---
id: S33126
aliases: [S33126]
kind: question
title: is lim chi(phi tensor W_b)/b > 1/2 for every non-stabilizer qubit state phi? (contains S32893)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S32893, S32892, S33120, S33127]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound, magic-qubit]
lean:
statement_sha: 3970edc8171be96f
---

## Statement

Is $\lim_{b\to\infty}\chi(\phi\otimes W_b)/b>\frac12$ for every qubit state $\phi$ that is not a stabilizer state?

## Description

The uniform version of [[S32893]] ($\phi=|0\rangle+2|1\rangle$, which gives $\lambda(3)>\frac12$ by [[S32892]]). For each $\phi$ the limit $\kappa_{\phi,\infty}$ exists and lies in $[\frac12,1]$ (monotone and subadditive in $b$), depends only on the single-qubit Clifford orbit of $\phi$, and equals $\inf_b\chi(\phi\otimes W_b)/b$ (Fekete). Upper bounds: $2\lceil b/2\rceil$ always; $\frac56b+O(1)$ for the two Clifford classes of harmonic $\phi$, the orbits of $|0\rangle+2|1\rangle$ and of $|0\rangle+(1+i)|1\rangle$ ([[S33130]]); for other $\phi$, e.g. the $T$ state, no construction below $2\lceil b/2\rceil$ is known. Known: every term of every decomposition is charged at rate $2^{-\tilde d_s}$ ([[S33120]]), so a negative answer needs decompositions made, up to $o(b)$ terms, of entangled terms of unbounded $R$-dimension. Equivalent (line 13, Proposition 7) to a mass lower bound $\sum_T2^{-\tilde d_s}\ge\eta b$ for decompositions with at most $(\frac12+\epsilon)b$ terms, and implied by the one-row form [[S33122]] ([[S33127]]).

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Sections 1.1, 1.6, 2.

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
