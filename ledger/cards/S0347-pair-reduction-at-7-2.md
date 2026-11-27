---
id: S0347
aliases: [S0347]
kind: theorem
title: pair reduction: a depth-2 decomposition of delta_{n,k} with a level-zero pair has r >= 2 + rho_2(delta + 1_{A minus (Q_1 xor Q_2)}); at (7,2) r >= 6 (first kind) and r >= 7 (second kind)
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S4200, S4230]
related: [S0328, S0344, S0329]
proofs: [writeup/series/08f_filtration.tex, attacks/dicke-program/proofs/free_weights_and_filtration.tex, attacks/dicke-program/proofs/f2_flatrank_sat.py]
referees: [attacks/round37-referee/referee-R23.md]
superseded_by:
tags: [Dicke, 2-adic, structure]
statement_sha: 272b422f1eede0b0
---

## Statement

Let $\delta_{n,k}=\sum_{i\le r}c_is_i$ have depth $2$ with level-zero set $I_0=\{1,2\}$. Then $A_1=A_2=:A$, $\mathbf 1_{H_1}+\mathbf 1_{H_2}=\sum_{i\in I_1}\mathbf 1_{A_i}$, and $r\ge2+\rho_2(\bar\delta_{n,k}+\mathbf 1_{A\setminus(Q_1\triangle Q_2)})$. If the two level-zero terms are, up to units, the parity-class states $u_{n,\epsilon}$ and $v_{n,\epsilon}$ with $\epsilon\equiv k$ mod $2$, then $A$ is the parity class of $k$ and $A\setminus(Q_1\triangle Q_2)$ is one of the two residue classes of the weight modulo $4$ inside $A$; calling the decomposition of the first kind if that class is the class of $k$ and of the second kind otherwise: at $(7,2)$ the first kind has $r\ge6$, attained by the rank-$6$ witness, and the second kind has $r\ge7$; at $(8,2)$ the first kind has $r\ge8$.

## Description

Note 8f, Theorem 6. The flat-rank value for the second kind at $(7,2)$ is a SAT computation ([[S0342]]'s encoding); the rest is prose. Together with Lemma 3 (dependencies of two and three flats) it structures a future rank-$5$ exclusion at $(7,2)$ by level-zero shape: a pair on a flat other than the parity class, three to five terms in a small dependency, or depth at least $3$ (`RANK5_DESIGN.md`). Note 8e's five-term identity [[S0344]] says such an exclusion must use the equal coefficients of the target.

## Evidence

`writeup/series/08f_filtration.tex` (Lemma 3, Theorem 6, Problem 7); source `attacks/dicke-program/proofs/free_weights_and_filtration.tex`; design `attacks/dicke-program/pipelines/RANK5_DESIGN.md`.

## History

- 2026-10-02 card created from Note 8f of the Dicke series.
- 2026-10-30 Round 36: S0346 refuted on its 'minimal' clause only; this card uses level relations (0) to (2), sealed as (L0) to (L2) in S4200. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Takes $\rho_2$ and $\rho_2(\delta_{7,2})\ge6$ only, which stand in S4230; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R23.md`): Minor. Relations follow from S4200. The private SAT step and the uncarded $\rho_2(\delta_{7,1})=4$ are replaced by hand proofs; Note 5's witness is not of the first kind, but another six-term decomposition is. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
