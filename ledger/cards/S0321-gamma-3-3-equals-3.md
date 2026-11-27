---
id: S0321
aliases: [S0321]
kind: computation
title: gamma(3,3) = 3; psi_{3,3} has exactly two three-term decompositions
status: proved
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0318]
related: []
proofs: [writeup/series/06b_two_w_states.tex, writeup/series/06e_w_product_additive.tex, attacks/dicke-program/proofs/w_tensor_w_data/exclude.py]
referees: []
superseded_by:
tags: [W-state, exact-values, computation]
statement_sha: dc9392625cbabfed
---

## Statement

$\gamma(3,3)=3$, and $\psi_{3,3}=W_3\otimes W_3$ has exactly two decompositions with three terms, the two forms of the block identity of [[S0318]].

## Description

Upper bound [[S0318]]; the exclusion of rank $2$ is an exact computation over the six-qubit dictionary (Note 6b, data table), and the count of three-term decompositions is Note 6e, Theorem 4, with an exact certificate (`proofs/gamma_3b_data/exact_rank3_34.py` runs the same decision path with no floating point). The additive bound [[S0317]] gives $3$ here, so this is its last tight cell beyond $\min(a,b)\le2$. Separability of both decompositions: drops $(1,1)$, largest $c=1/3$ ([[S0336]]).

## Evidence

`writeup/series/06b_two_w_states.tex` (data table), `writeup/series/06e_w_product_additive.tex` (Theorem 4); scripts `attacks/dicke-program/proofs/w_tensor_w_data/exclude.py`, `attacks/dicke-program/proofs/w_tensor_w_data/exact_check.py`, `attacks/dicke-program/proofs/w_product_additive_data/show33.py`; list `attacks/dicke-program/proofs/structured_rank/results/analysis_psi33.json`.

## History

- 2026-10-02 card created from Notes 6b and 6e of the Dicke series.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
