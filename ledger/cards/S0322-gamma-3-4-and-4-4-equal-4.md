---
id: S0322
aliases: [S0322]
kind: computation
title: gamma(3,4) = gamma(4,4) = 4
status: deprecated
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316, S0317, S0318, S0326]
related: []
proofs: [writeup/series/06e_w_product_additive.tex, attacks/dicke-program/proofs/w_product_additive.tex, attacks/dicke-program/proofs/gamma_3b_data/exact_rank3_34.py, attacks/dicke-program/proofs/w_product_additive_data/slicelift.py]
referees: []
superseded_by: S0372
tags: [W-state, exact-values, computation]
statement_sha: e346b5b8611c70fc
---

## Statement

$\gamma(3,4)=4$ and $\gamma(4,4)=4$; hence $\gamma(a,b)\ge4$ for all $a\ge3$, $b\ge4$.

## Description

Note 6e, Theorem 4. Upper bounds are the product bound [[S0318]]. The rank-$3$ exclusion at $(3,4)$ has two independent certificates: an exhaustive search over the five-qubit dictionary of $g_2\otimes g_3$ (parity compression, [[S0326]]), and slice-and-lift from the two optimal decompositions of $\psi_{3,3}$ ([[S0321]]; every three-term decomposition of $\psi_{3,4}$ would restrict to one of them, and neither lifts). $(4,4)$ follows by monotonicity. The exclusion at $(3,4)$ is re-run with no floating point in the decision path (`exact_rank3_34.py`). The additive bound [[S0317]] gives $3$ at both cells, so it is strict from here on.

## Evidence

`writeup/series/06e_w_product_additive.tex` (Theorem 4, Lemmas 5 to 7, Proposition 8 on the soundness of the rank-3 search); scripts in `attacks/dicke-program/proofs/w_product_additive_data/` and `attacks/dicke-program/proofs/gamma_3b_data/`.

## History

- 2026-10-02 card created from Note 6e of the Dicke series.
- 2026-10-04 deprecated (paper review, issue 1): the Description claims two independent certificates of $\gamma(3,4)\ge4$; the proof as written (`writeup/dicke-proxy/paper/main.tex`, proof of the $W$-product theorem, item 3) has one certificate of record, the exact slice-and-lift `gamma_3b_data/exact_rank3_34.py`, with the five-qubit projection search as a confirming run that rounds in floating point before its exact recheck. Superseded by [[S0372]], which states what is certified and by which artifacts.
