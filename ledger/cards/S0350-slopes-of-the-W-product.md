---
id: S0350
aliases: [S0350]
kind: theorem
title: slopes lambda(a) = lim_b gamma(a,b)/b exist; c** = inf lambda(a)/a; 1/2 <= lambda(3) <= 5/6; gamma(3^j, t 3^j) <= ab/4 + 3t/4; gamma >= ab/4 at every cell with ab <= 20
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0317, S0318, S0319, S0321, S0372, S0323, S0324]
related: [S0339, S0320]
proofs: [writeup/series/06g_layer_constants_more.tex, attacks/dicke-program/proofs/strengthenings.tex]
referees: [attacks/round36-referee/referee-N57.md]
superseded_by:
tags: [W-state, layer-constant]
statement_sha: 6cb893751bd4b04c
---

## Statement

For fixed $a\ge1$, $b\mapsto\gamma(a,b)$ is nondecreasing and subadditive, so $\lambda(a)=\lim_b\gamma(a,b)/b=\inf_b\gamma(a,b)/b$ exists, and $c^{**}=\inf_{a\ge1}\lambda(a)/a$, $\frac12\le\lambda(a)\le\lceil a/2\rceil/2$, $\lambda(1)=\lambda(2)=\frac12$, $\frac12\le\lambda(3)\le\frac56$. For $a=3^j$, $b=t3^j$: $\gamma(3^j,t3^j)\le ab/4+3t/4$ and $\lambda(3^j)\le3^j/4+\frac34 3^{-j}$. The conjecture $\gamma(a,b)\ge ab/4$ holds at every cell with $\min(a,b)\le2$ and at $(3,3)$, $(3,4)$, $(3,5)$, $(3,6)$, $(4,4)$, $(4,5)$, which are all the cells with $ab\le20$; the smallest open cells are $(3,7)$, $(3,8)$, $(4,6)$.

## Description

Note 6g, Theorem 4. Subadditivity in $b$ is the union of two $K_{a,b}$ patterns; the upper bounds on $\lambda$ are [[S0318]] and [[S0319]]; $\lambda(3)\ge1/2$ from [[S0317]]; the verified cells are [[S0321]] to [[S0324]]. Problem 5 of the note: is $\lambda(a)=a/4$ for some even $a\ge4$?

## Evidence

`writeup/series/06g_layer_constants_more.tex` (Theorem 4, Problem 5); source `attacks/dicke-program/proofs/strengthenings.tex`.

## History

- 2026-10-02 card created from Note 6g of the Dicke series.
- 2026-10-03 the cross-check caveat on [[S0323]] to [[S0325]] is discharged (two independent enumerations of the (3,4) list agree); Description updated.
- 2026-10-04 `uses`: [[S0322]] replaced by [[S0372]] (S0322 deprecated and superseded by S0372 after the paper review of issue 1; the facts used here are unchanged).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N57.md`): Correct. 06g Theorem 4 proves every clause from S0318, S0319, S0321, S0372, S0323, S0324. Arithmetic and cell list rechecked. Lower bounds at $(4,4),(3,6),(4,5)$ rest on `proved` computation cards. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
