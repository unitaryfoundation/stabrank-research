---
id: S0346
aliases: [S0346]
kind: theorem
title: closed route: pi-adic level counting; depth <= 1 forces r >= rho_2, and at k = 2 the counting inequalities are met by r = n/2 + O(log n) at depth 2 or 3 and by O(n^(2^(1 - floor(D/2)))) at depth D
status: refuted
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0371, S0342]
related: [S0054, S0164, S0165, S0341, S4200]
proofs: [writeup/series/08f_filtration.tex, attacks/dicke-program/proofs/free_weights_and_filtration.tex, attacks/dicke-program/proofs/filtration_levels.py]
referees: []
superseded_by: S4200
tags: [Dicke, obstruction, closed-route, 2-adic]
statement_sha: f6a6529ed49e4c59
---

## Statement

Write a decomposition $\delta_{n,k}=\sum_{i\le r}c_is_i$ into primitive stabilizer states $s_i=i^{q_i}\mathbf 1_{A_i}$ in normal form with depth $D=-\min_iv_\pi(c_i)$ and levels $\lambda_i=v_\pi(c_i)+D$; each $s_i$ has the digit sets $A_i$, a hyperplane or trivial $H_i$, and a quadric $Q_i$ with $s_i=\mathbf 1_{A_i}+i\pi\mathbf 1_{H_i}+i\pi^2\mathbf 1_{Q_i}-\pi^3\mathbf 1_{H_i\cap Q_i}$. Then: (1) if $D\le1$ then $r\ge\rho_2(\delta_{n,k})$; (2) if $D=2$ then $\bar\delta$ is a sum over $\mathbb F_2$ of at most $r(r+3)/2$ indicators of flats and quadrics of flats; (3) for every $D$, $\bar\delta$ is a sum of indicators of intersections of at most $2^{\lfloor D/2\rfloor}$ of the $4r$ sets $A_i,H_i,Q_i,H_i\cap Q_i$; (4) at $k=2$ these inequalities are satisfied by every $r\ge r_D(n)$ with $r_0=r_1=\rho_2(\delta_{n,2})\le n^2/8+O(n\log n)$, $r_2=r_3=n/2+O(\log n)$, and $r_D=O(n^{2^{1-\lfloor D/2\rfloor}})$ for $D\ge4$, so no lower bound deduced from them by counting sets exceeds these functions. Moreover at $(5,2)$, $(6,2)$, $(5,3)$, $(6,3)$, $(7,3)$ every minimal decomposition has depth $\ge2$ and the known minimal decompositions have depth exactly $2$, and at $(7,2)$ every decomposition with at most five terms has depth $\ge2$.

## Description

Note 8f, Lemma 1, Theorem 2 (the level relations at levels $0$, $1$, $2$ with the carry term $\sum\mathbf 1_{A_i\cap A_k}$), Theorem 4, and Corollary 5 (route record). The counting route is closed at depth $\ge2$; what it leaves is the structure of level zero, used in [[S0347]] to shape a rank-$5$ exclusion at $(7,2)$. Farrokh's exact-residual program ([[S0054]], [[S0164]], [[S0165]]: valuation classes and carries) is the same filtration at $k=5$ with optimality as the extra input.

## Evidence

`writeup/series/08f_filtration.tex` (Lemma 1, Theorems 2 and 4, Corollary 5); source `attacks/dicke-program/proofs/free_weights_and_filtration.tex`; script `attacks/dicke-program/proofs/filtration_levels.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N44.md`, under this card.

## History

- 2026-10-02 card created from Note 8f of the Dicke series (closed route).
- 2026-10-04 `uses`: [[S0327]] replaced by [[S0371]] (S0327 deprecated and superseded by S0371 after the paper review of issue 1; the facts used here are unchanged).
- 2026-10-10 round 29: the last clause ("at $(7,2)$ every decomposition with at most five terms has depth $\ge2$") is extended to six terms by [[S0767]] (via $\rho_2(\delta_{7,2})=7$, [[S0766]]) and sharpened to depth $\ge3$ for at most five terms by [[S1180]]; item 3 holds for every $0/1$ target and feeds the MOD$_3$ level counting [[S1346]] (referee route 40 re-checked the carry lemma).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N44.md`): Wrong. Depth clause false for Note 0's "minimal": the ten point masses of $\delta_{5,2}$ are a minimal decomposition of depth $0$. Proof covers only $r=\chi$. Clauses (1)-(4) and $(7,2)$ stand. |
- 2026-10-30 Round 36: Wrong (attacks/round36-referee/referee-N44.md): the ten point masses of $\delta_{5,2}$ are an irredundant decomposition of depth 0. Everything else stands in S4200; see attacks/round36-referee/Y4-report.md.
