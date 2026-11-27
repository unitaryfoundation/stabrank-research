---
id: S32898
aliases: [S32898]
kind: lemma
title: layer coverage - a term of psi_{3,b} whose slices at e_1, e_2, e_3 lie on three distinct cosets meets at most k_s + 3 layer points in those rows; all-X-entangled near-optimal decompositions have mean slice dimension >= 3 - o(1)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0326, S0373, S32891]
related: [S0367, S0368]
proofs: [attacks/round52-first-rungs/04-adversary.md]
referees: [attacks/round52-first-rungs/08-referee-04.md]
superseded_by:
tags: [W-state, structure]
lean:
statement_sha: 827bf8e7c7767c00
---

## Statement

Let $s\in\mathcal D(3,b)$ with slices $s_p$, slice-support direction $D_s$ and $k_s=\dim D_s$ as in [[S32891]], and let $\operatorname{cov}(s)$ be the number of pairs $(i,j)\in\{1,2,3\}\times R$ with $e_i+f_j\in\operatorname{supp}s$. Every decomposition $T$ of $\psi_{3,b}$ has $\sum_{s\in T}\operatorname{cov}(s)\ge3b$. Always $\operatorname{cov}(s)\le3(k_s+1)$; if exactly one pair among the slices $s_{e_1},s_{e_2},s_{e_3}$ (those that are nonzero) shares a support, $\operatorname{cov}(s)\le2k_s+3$; if the nonzero slices among $s_{e_1},s_{e_2},s_{e_3}$ have pairwise distinct supports, $\operatorname{cov}(s)\le k_s+3$. Hence if every term of $T$ is of the last kind, $\sum_{s\in T}k_s\ge3b-3|T|$.

## Description

Proof: in a coset of $D_s$ the layer points $f_j$, $j\in J$, give $|J|-1$ independent vectors $f_j+f_{j_0}\in D_s$; for distinct cosets the classes are disjoint and the vectors over all classes stay independent (each has a private coordinate). Use with [[S32891]] and line 01's Theorem A: if $\lambda(3)=\frac12$, a counterexample consists almost entirely of Schmidt-rank-4 terms that are X-entangled or have large slices, and when they are almost all X-entangled their slices have mean dimension at least $3-o(1)$, so a typical slice has at least $8$ points, at most half on the layer. A proof of R1 along these lines must show that this much junk cannot cancel exactly in all four rows.

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.6, Lemma 11.

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
