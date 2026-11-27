---
id: S34760
aliases: [S34760]
kind: lemma
title: hexad lemma - six distinct points of F_2^n with zero sum, with any signs, have stabilizer rank at most 2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S34761, S34762, S34764]
proofs: [attacks/round52-first-rungs/69-subcubic-third-layer.md]
referees: [attacks/round52-first-rungs/73-referee-69.md]
superseded_by:
tags: [Dicke, third-layer, upper-bound, junk, cleaning]
lean:
statement_sha: fc4163940bc5b25e
---

## Statement

Let $j_1,\dots,j_6\in\mathbb F_2^n$ be distinct with $j_1+\dots+j_6=0$. Then for all $\epsilon_1,\dots,\epsilon_6\in\{\pm1\}$, $\chi\big(\sum_{a=1}^6\epsilon_a|j_a\rangle\big)\le2$.

## Description

With $\ell=j_1+j_2+j_3=j_4+j_5+j_6$ (never one of the $j_a$, by distinctness), $\{j_1,j_2,j_3,\ell\}$ and $\{j_4,j_5,j_6,\ell\}$ are affine planes. Every $\pm1$-valued function on a plane is a stabilizer state (all Boolean functions of two bits have degree $\le2$). Put $\lambda$ at $\ell$ in the first plane and $-\lambda$ in the second; the sum is the target.

The point $\ell$ is a *link*: it lies in two cleaners and cancels. Six points in general position cost three 2-point terms; a zero-sum hexad costs two. This is the mechanism behind the $\frac1{15}$ tile [[S34761]]: the junk points of six 7-block sieve pairs form a hexad.

## Evidence

`attacks/round52-first-rungs/69-subcubic-third-layer.md`, Section 1.1.

## History

- 2026-11-22 created in round 52 by line 69.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/73-referee-69.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
