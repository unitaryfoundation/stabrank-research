---
id: S37063
aliases: [S37063]
kind: theorem
title: LE implies the existence form of NP-B-poly at every threshold, hence the second-layer milestone
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S0004]
assumes: [S37062]
concludes: [S37105]
related: [S37106, S1125, S37060, S37061, S36822]
proofs: [attacks/round55-beyond-linear/18-LNP0.md]
referees: [attacks/round55-beyond-linear/22-referee-18.md]
superseded_by:
tags: [padding, reduction, W-state, second-layer]
lean:
statement_sha: a73c04e0eab03e34
---

## Statement

If the answer to S37062 is yes for the vectors $h=W_a\otimes W_b$ ($a,b\ge1$), then S37105 holds with every $A\ge1$ and $p_*\ge1$.

## Description

Specialization: for $h=W_a\otimes W_b$, S37062 supplies an optimal decomposition $T$ ($|T|=\gamma(a,b)$) and a top term $t$ that no sub-sum $P\subseteq T\setminus\{t\}$ pads; in particular none with $|P|\le r_0$ sharing a block-directed Hermitian Pauli with $t$, whatever the block projection. That is the statement of S37105 for all $A$, $p_*$, $r_0$. With S37106, a yes therefore gives $\chi(D^n_2)\ge n^{1+\epsilon}$ for every $\epsilon<\frac17$ (S1125). Only the instances $h=W_a\otimes W_b$ are needed; the general form of S37062 is what a local (all-vector) proof would establish.

## Evidence

`attacks/round55-beyond-linear/18-LNP0.md`, Sections 1.5 and 2.

## History

- 2026-11-23 created in round 55 by line 18 (LNP0).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/22-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
