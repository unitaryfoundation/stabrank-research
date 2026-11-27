---
id: S37062
aliases: [S37062]
kind: question
title: Q-LE - does every nonzero vector have an optimal decomposition with a term of maximal dimension that no sub-sum pads; first test the nine-term petal vector h_3 outside the profile class
status: stated
priority: parked
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S37060]
assumes: []
concludes: []
related: [S37061, S37063, S37105, S37106, S37104, S36863, S36862, S1125]
proofs: []
referees: []
superseded_by:
tags: [padding, local, switching, structure, second-layer]
lean:
statement_sha: 714e69b286224057
---

## Statement

Is the following true for every nonzero vector $h$ on any number of qubits: there are a set $T$ of $\chi(h)$ pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ and $\sum_{u\in T}c_uu=h$, and a $t\in T$ with $\dim A_t=\max_{u\in T}\dim A_u$, such that no $P\subseteq T\setminus\{t\}$ satisfies $c_tt+\sum_{u\in P}c_uu\equiv0$ on $A_t$? In particular, is it true for $h=h_3$ of S37060?

## Description

LE ("local existence"), the weakest local padding statement left after LNP0 fell (S37101, S37060): one good optimal decomposition and one good top term per vector, any profile. A yes implies the existence form S37105 by specializing to $h=W_a\otimes W_b$ (S37063), hence S1125 by S37106. A no at some $h$ shows, by inflation (S36862: every optimal decomposition of $h\otimes|+\rangle^{\otimes m}$ is inflated, paddings and top terms are preserved), that no argument valid for all vectors proves S37105, at any block projection and with shared block Paulis.

First test, $h_3$ (24 support points, rank 9): its optimal decompositions of lexicographically minimal profile ($n_3=1$, $n_2=8$) all pad their unique top term (S37061), so a yes needs a decomposition of higher profile (two 3-flats, a 4-flat, ...) with an unpadded top term. Known: every optimal decomposition of $h_3$ has, for each nonzero linear functional $\ell$ on the 3-qubit register, a term meeting both halves $\{\ell=0\}$, $\{\ell=1\}$ (each half carries a rank-5 copy of the five-term circuit vector). For the five-term circuit vector the answer is yes (S37104). Not a restatement: no size hypothesis, all vectors; no lower bound on any rank implies it.

## Evidence

`attacks/round55-beyond-linear/18-LNP0.md`, Sections 1.5 and 2.

## History

- 2026-11-23 created in round 55 by line 18 (LNP0).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
