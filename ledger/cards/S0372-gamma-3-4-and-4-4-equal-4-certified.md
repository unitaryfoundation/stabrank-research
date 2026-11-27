---
id: S0372
aliases: [S0372]
kind: computation
title: gamma(3,4) = gamma(4,4) = 4, by one exact slice-and-lift certificate at (3,4)
status: proved
priority: archived
date: 2026-10-04
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316, S0317, S0318, S0321, S0326, S0373]
related: [S0323, S0324, S0325, S0350]
proofs: [writeup/dicke-proxy/paper/main.tex, writeup/series/06e_w_product_additive.tex, attacks/dicke-program/proofs/gamma_3b_data/exact_rank3_34.py, attacks/dicke-program/proofs/gamma_3b_data/results/exact_rank3_gg_2_3.json]
referees: []
superseded_by:
tags: [W-state, exact-values, computation]
statement_sha: e346b5b8611c70fc
---

## Statement

$\gamma(3,4)=4$ and $\gamma(4,4)=4$; hence $\gamma(a,b)\ge4$ for all $a\ge3$, $b\ge4$.

## Description

Replaces [[S0322]], whose Description claimed two independent certificates of $\gamma(3,4)\ge4$. The paper (`writeup/dicke-proxy/paper/main.tex`, appendix subsection "The value $\gamma(3,4)=4$", proof of the $W$-product theorem, item 3) has one proof of record and two confirming runs.

Upper bounds: $\gamma(3,4)\le4$ and $\gamma(4,4)\le4$ are the product bound [[S0318]].

Lower bound at $(3,4)$, proof of record. By parity compression [[S0326]], $\gamma(3,4)=\chi(g_2\otimes g_3)$ with $g_m$ the indicator of the strings of weight at most $1$ on $m$ qubits. The certificate `exact_rank3_34.py` (record `results/exact_rank3_gg_2_3.json`, sha256 `2372696030474083…`) has no floating-point operation in any decision: the dictionary $L_4$ of the $36{,}720$ four-qubit stabilizer states is re-verified by an integer test of the canonical form and by its count; slicing $g_2\otimes g_3$ along the last qubit gives $g_2\otimes g_2$ at $0$ and $g_2\otimes|00\rangle$ at $1$, and a three-term decomposition restricts at $0$ to a three-term decomposition of $g_2\otimes g_2$ with every term visible, since $\chi(g_2\otimes g_2)=\gamma(3,3)=3$ ([[S0321]], [[S0317]]); the three-term decompositions of $g_2\otimes g_2$ are enumerated by exact pivot reduction over $\mathbb Z[i]$, proportionality of residues decided by projective hashing modulo the prime $2{,}013{,}265{,}921$ (exact for entries of modulus at most $8$), and the $2$ candidate triples are confirmed by Gaussian elimination over $\mathbb Q(i)$ (they are the two decompositions of [[S0321]], so that card's uniqueness clause is re-derived here); each lifted term's slice at $1$ is $0$ or a fourth root of unity times a Pauli translate of its slice at $0$, $65$ options per term, and all $2\times65^3=549{,}250$ patterns are checked over $\mathbb Z[i]$, none summing to $g_2\otimes|00\rangle$. Hence $\chi(g_2\otimes g_3)\ge4$.

Confirming runs, not of record. The projection search of the paper's `prop:search` (complete by the three soundness lemmas `lem:fiber`, `lem:two`, `lem:param`), run over all pairs $(Q,\epsilon)$ with nonzero $X$-part against the complete five-qubit dictionary $L_5$ ($2{,}423{,}520$ states), found no decomposition; its stabilizer test rounds floating-point candidates at tolerance $10^{-7}$ before an exact recheck against $L_5$, so it is a confirmation and not the certificate (`w_product_additive_data/rank3.py`, log `gg_2_3.log`). The same search in enumeration mode produced the same two base decompositions, whose exact lift also found none (`w_product_additive_data/slicelift.py`, `gamma_3b_data/ctrl_34.py`).

$(4,4)$: $\gamma(4,4)\ge\gamma(3,4)=4$ by restricting one coordinate of the left factor to $0$ ([[S0301]]), and monotonicity in each argument gives $\gamma(a,b)\ge4$ for $a\ge3$, $b\ge4$.

Not an input to this card: the complete list of $11{,}208$ optimal (four-term) decompositions of $g_2\otimes g_3$ is [[S0325]]. Its two independent enumerations (the one-up slice-and-lift list `structured_rank/results/oneup_gg_2_3.json` and the item-method list `structured_rank/results/chain_decompositions_gg_2_3.json`, identical as sets; the Perlmutter re-run `sd-wprod-val-item-23b`, record sha256 `c1756dc1…`) certify that list, which the paper uses for $\gamma(3,5)$, $\gamma(3,6)$, and $\gamma(4,5)$ ([[S0323]], [[S0324]]); they do not exclude three-term decompositions and carry no weight in $\gamma(3,4)=4$. The additive bound [[S0317]] gives $3$ at both cells, so it is strict from here on.

## Evidence

`writeup/dicke-proxy/paper/main.tex` (appendix "The value $\gamma(3,4)=4$": `lem:fiber`, `lem:two`, `lem:param`, `prop:search`, and the proof of the $W$-product theorem, items 2 to 4); `writeup/series/06e_w_product_additive.tex` (Theorem 4, Lemmas 5 to 7, Proposition 8); `attacks/dicke-program/proofs/gamma_3b_data/exact_rank3_34.py` with `results/exact_rank3_gg_2_3.json` (2 base decompositions, 549,250 lift patterns, 0 solutions, 552 s) and the pod copy under `results/pod_2026-10-02/`; confirming runs in `attacks/dicke-program/proofs/w_product_additive_data/` (`rank3.py`, `slicelift.py`, logs); the 11,208 list and its enumerations in `attacks/dicke-program/proofs/structured_rank/` (DESIGN.md, `results/`).

## History

- 2026-10-04 created as the replacement of [[S0322]] after the paper review of issue 1: one exact certificate of record at $(3,4)$, two confirming runs, and the $11{,}208$ list named as not an input.
- 2026-10-05 `uses` gains [[S0373]] (the slice lemma `lem:slice`, which this proof invokes; now machine-checked).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
