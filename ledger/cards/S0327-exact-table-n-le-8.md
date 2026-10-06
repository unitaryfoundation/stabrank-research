---
id: S0327
aliases: [S0327]
kind: computation
title: exact chi(D^n_k) for n <= 8: all cells except (7,2), (8,2), (8,3), which lie in {5, 6}
status: deprecated
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0311, S0314, S0315, S0328, S0329]
related: [S0035, S0034]
proofs: [writeup/series/05_exact_values.tex, lean/status.json]
referees: []
superseded_by: S0371
tags: [Dicke, exact-values, computation]
statement_sha: 6ba6b284be6226af
---

## Statement

For $n\le8$ and $1\le k\le n/2$: $\chi(D^n_1)=\lceil n/2\rceil$; $\chi(D^4_2)=\chi(D^5_2)=\chi(D^6_3)=2$; $\chi(D^6_2)=\chi(D^7_3)=\chi(D^8_4)=3$; $5\le\chi(D^7_2)\le6$, $5\le\chi(D^8_2)\le6$, $5\le\chi(D^8_3)\le6$; and $\chi(D^9_4)\ge5$. The minimal decompositions of $D^5_2$, $D^6_2$, $D^7_3$, and $D^8_4$ are unique.

## Description

Note 5, Theorem 1 and Corollary 3. Upper bounds: explicit decompositions, all machine-checked in Lean (modules `Dicke.DickeW4Rank2` through `Dicke.DickeD82Rank6`, fourteen cells); lower bounds: the linear bound [[S0311]] where it is tight, [[S0328]] at $(7,2)$ propagated by [[S0314]]. Uniqueness and $\chi(D^7_2)\ge4$ are exact dictionary computations (Proposition 5). The three open cells are decided together by a rank-$5$ exclusion at $(7,2)$ (slicing). The equality cells of the linear bound are classified in [[S0349]]; the depth and pair structure of any five-term decomposition of $\delta_{7,2}$ is [[S0346]] and [[S0347]].

## Evidence

`writeup/series/05_exact_values.tex` (Theorem 1, Table 1, Proposition 5); Lean cell modules in `lean/Dicke/` with the table in `lean/status.json`; pipelines `attacks/dicke-program/pipelines/exact_certify.py`, `attacks/dicke-program/pipelines/results/exact_certificate.json`.

## History

- 2026-10-02 card created from Note 5 of the Dicke series.
- 2026-10-04 deprecated (paper review, issue 1): the last sentence of the Statement claims that the minimal decompositions of $D^5_2$, $D^6_2$, $D^7_3$, and $D^8_4$ are unique, while the paper (`writeup/dicke-proxy/paper/main.tex`, `thm:table` and `prop:exact`, appendix "Uniqueness by exact computation") proves uniqueness of the optimal decompositions, those with $\chi$ terms; minimality is a weaker property and no list of minimal decompositions is computed. Superseded by [[S0371]], same values, uniqueness clause corrected.
- 2026-10-05 Lean pointers moved from `attacks/dicke-program/pipelines/lean/` to `lean/`, the modules' tracked home since 2026-10-05; no `lean:` field, the card is deprecated in favor of [[S0371]].
