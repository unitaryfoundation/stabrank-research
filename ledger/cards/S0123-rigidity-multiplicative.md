---
id: S0123
aliases: [S0123]
kind: theorem
title: rigidity is multiplicative; stabilizer states of a rigid tensor product are product states
status: refereed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0120, S0122, S0136]
related: [S0105, S0124]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N35.md]
superseded_by:
tags: [exact, rigid, tensor]
statement_sha: 65264da57f018c86
---

## Statement

For stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ and $V'\subseteq\mathbb Q(i)^{2^{n'}}$: $V\otimes V'$ is rigid ([[S0120]]) iff $V$ and $V'$ are rigid, and then $\Sigma(V\otimes V')=\{s\otimes s':s\in\Sigma(V),\ s'\in\Sigma(V')\}$.

## Description

A stabilizer state $w\in V\otimes V'$ has, across the cut, Schmidt vectors that are pairwise orthogonal stabilizer states lying in $V$ (partial contractions of $w$); if the Schmidt rank is $2^r$ with $r\ge1$, two of them form a Pauli pair (local Clifford image of $|0\rangle,|1\rangle$) whose span contains six rays, contradicting hereditary rigidity ([[S0136]], [[S0122]]). So $r=0$ and $w$ is a product of rays. Re-proves the rigidity of the tower $V_1^{\otimes m}$ of [[S0105]] in one line and removes the worry that tensor products of spans contain non-product stabilizer states: they do only when **both** factors contain a Pauli pair of rays.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Thm 3.1, Prop 3.4.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`: full re-derivation of the Schmidt argument; four-qubit enumeration `scripts/r28_04_product_rays.py` confirms ray counts of products).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Correct. Bipartite normal form plus contraction puts Schmidt vectors in $\Sigma(V)$; $r\ge1$ contradicts independence of $B$; counting gives both directions for nonzero $V,V'$. |
