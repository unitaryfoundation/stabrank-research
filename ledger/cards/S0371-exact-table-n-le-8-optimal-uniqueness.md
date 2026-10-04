---
id: S0371
aliases: [S0371]
kind: computation
title: exact chi(D^n_k) for n <= 8: all cells except (7,2), (8,2), (8,3), which lie in {5, 6}; D^5_2, D^6_2, D^7_3, D^8_4 have exactly one optimal decomposition
status: proved
date: 2026-10-04
round: attacks/dicke-program
uses: [S0001, S0004, S0311, S0314, S0315, S0328, S0329]
related: [S0035, S0034, S0349, S0346, S0347, S0326]
proofs: [writeup/dicke-proxy/paper/main.tex, writeup/series/05_exact_values.tex, attacks/dicke-program/pipelines/lean/status.json, attacks/dicke-program/pipelines/exact_certify.py, attacks/dicke-program/pipelines/results/exact_certificate.json]
referees: []
superseded_by:
tags: [Dicke, exact-values, computation]
statement_sha: 99e9e9db7330cbd2
---

## Statement

For $n\le8$ and $1\le k\le n/2$: $\chi(D^n_1)=\lceil n/2\rceil$; $\chi(D^4_2)=\chi(D^5_2)=\chi(D^6_3)=2$; $\chi(D^6_2)=\chi(D^7_3)=\chi(D^8_4)=3$; $5\le\chi(D^7_2)\le6$, $5\le\chi(D^8_2)\le6$, $5\le\chi(D^8_3)\le6$; and $\chi(D^9_4)\ge5$. Each of $D^5_2$, $D^6_2$, $D^7_3$, and $D^8_4$ has exactly one optimal decomposition, that is, exactly one decomposition with $\chi$ terms.

## Description

Replaces [[S0327]], whose last sentence said that the minimal decompositions of these four states are unique. What is proved is uniqueness of the optimal decompositions: the paper's theorem on the table of values (`thm:table` in `writeup/dicke-proxy/paper/main.tex`) and its proposition on exact computation (`prop:exact`, appendix "Uniqueness by exact computation") list the complete sets of two-term decompositions (exactly one for $D^5_2$) and of three-term decompositions (exactly one each for $D^6_2$, $D^7_3$, and $D^8_4$), and these are the optimal decompositions because the four ranks are $2$, $3$, $3$, and $3$. A minimal decomposition (one with no proper sub-sum equal to the target) need not be optimal, and no list of minimal decompositions is computed; [[S0326]] records in a neighboring setting that optimality cannot be weakened to minimality.

Values: upper bounds are explicit decompositions, machine-checked in Lean (modules `Dicke.DickeW4Rank2` through `Dicke.DickeD82Rank6`, fourteen cells; table in `pipelines/lean/status.json`). Lower bounds: the linear bound [[S0311]] where it is tight, [[S0328]] at $(7,2)$ propagated by slice monotonicity [[S0314]] to $(8,2)$, $(8,3)$, and $(9,4)$. The uniqueness statements and the bound $\chi(D^7_2)\ge4$ (not carded on its own) are exact dictionary computations: every vector is a Gaussian-integer vector, every decision is an equality of such vectors or an exact linear solve over $\mathbb Q(i)$, and hashing only groups equal vectors, the groups being split by comparing the vectors themselves (paper, appendix "Uniqueness by exact computation" and the Certificates paragraph). The three open cells are decided together by a rank-$5$ exclusion at $(7,2)$. The equality cells of the linear bound are classified in [[S0349]]; the depth and pair structure of any five-term decomposition of $\delta_{7,2}$ is [[S0346]] and [[S0347]].

## Evidence

`writeup/dicke-proxy/paper/main.tex` (`thm:table`, `prop:exact`, proof of `cor:propagate` and `thm:table`, the Certificates paragraph of the appendix on exact values); `writeup/series/05_exact_values.tex` (Theorem 1, Table 1, Proposition 5); Lean cell modules in `attacks/dicke-program/pipelines/lean/Dicke/` with the table in `attacks/dicke-program/pipelines/lean/status.json`; `attacks/dicke-program/pipelines/exact_certify.py` and its record `attacks/dicke-program/pipelines/results/exact_certificate.json`.

## History

- 2026-10-04 created as the replacement of [[S0327]] after the paper review of issue 1: the uniqueness clause now says optimal, as the paper proves; the values are unchanged.
