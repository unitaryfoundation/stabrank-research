---
id: S1623
aliases: [S1623]
kind: proposition
title: depth exactly 3 with empty level 1 and a common odd part - the quadric terms cancel and the target is a sum of floor(|I0|/2) + 2|I2| + |I3| flats, so r >= (rho_2 + 3)/2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0766, S1622, S4200, S4230]
assumes: []
concludes: []
related: [S1180, S1181, S1182, S0347, S0060, S1120]
proofs: [attacks/round30-structure/01-bounded-depth.md]
referees: [attacks/round30-structure/10-referee-01.md, attacks/round36-referee/referee-N40.md]
superseded_by:
tags: [Dicke, 2-adic, F2, structure]
statement_sha: 00d1382eb1e510e6
---

## Statement

In the setting of [[S1622]] let $D=3$, $I_1=\emptyset$, and suppose there is a flat $H$ (allowing $\emptyset$ and $\mathbb F_2^n$) with $H_i=H\cap A_i$ for every $i\in I_0$. Then
$$\bar\delta=\sum_{i\in I_0}\epsilon_i\mathbf 1_{A_i}+\sum_{k\in I_2}\big(\mathbf 1_{H\cap A_k}+\mathbf 1_{A_k\setminus H_k}\big)+\sum_{l\in I_3}\mathbf 1_{A_l},$$
a sum of at most $\lfloor|I_0|/2\rfloor+2|I_2|+|I_3|$ flats, so $r\ge(\rho_2(\bar\delta)+3)/2$. For $\delta=\mathbf 1_{\Lambda_2}$ on $\mathbb F_2^7$ and $r\le5$ this forces $r=5$, $I_0=\{1,2\}$ a same-flat pair on a flat $A$ with $H_1=H_2$ equal to $A$ or a hyperplane coset of $A$, $\epsilon_1+\epsilon_2=1$, $|I_2|=3$ and no further terms, and, taking $H:=H_1$ (which satisfies the hypothesis), $\bar\delta=\mathbf 1_A+\sum_{k\le3}(\mathbf 1_{H\cap A_k}+\mathbf 1_{A_k\setminus H_k})$ a $7$-flat representation and $\sum_{k\le3}\mathbf 1_{A_k}=\mathbf 1_{A\setminus(Q_1\triangle Q_2)}$.

## Description

Proof: with $I_1=\emptyset$, $e_2((H_i)_{I_0})=\mathbf 1_He_2((A_i)_{I_0})$ and $\sum_{I_0}\mathbf 1_{H_i\cap Q_i}=\mathbf 1_H\sum_{I_0}\mathbf 1_{Q_i}$; multiplying relation (2) by $\mathbf 1_H$ and using (1) ($\sum_{I_0}\mathbf 1_{H_i}=0$) gives $\mathbf 1_H\sum\mathbf 1_{Q_i}+\mathbf 1_He_2(A_{I_0})=\sum_{I_2}\mathbf 1_{H\cap A_k}$, so the top-class terms of the level-3 relation collapse to flats. By (0), $\sum_{I_0}\epsilon_i\mathbf 1_{A_i}$ is a sum of at most $\lfloor|I_0|/2\rfloor$ flats. Then $2r\ge2(|I_0|+|I_2|+|I_3|)\ge\rho_2+2|I_0|-\lfloor|I_0|/2\rfloor\ge\rho_2+3$. At $n=7$, $\rho_2(\delta_{7,2})=7$ ([[S0766]]); with $a,b,c=|I_0|,|I_2|,|I_3|$, $a+b+c\le5$ and $\lfloor a/2\rfloor+2b+c\ge7$ only $(2,3,0)$ remains, and $H=\emptyset$ leaves at most $4$ flats. The relation $\sum_{I_2}\mathbf 1_{A_k}=\mathbf 1_{A\setminus(Q_1\triangle Q_2)}$ is relation (2) for an even pair ([[S1624]]).

What it shows: the obstruction to turning the level relations into a flat count (which would be quadratic, [[S0060]]) is exactly the non-flat terms $\mathbf 1_{H_i\cap Q_i}$ with distinct odd parts and the level-1 quadrics; where they cancel, the count is $\rho_2$. At large $n$ this class of decompositions is already expensive by the closure [[S1120]] (every decomposition of depth $\le3$ has $\ge\lceil N/D_2(a_N+5)\rceil$ terms), so the value is the exact finite test at $(7,2)$: enumerate the 7-flat representations of $\bar\delta_{7,2}$ of the displayed shape (SAT as in [[S0342]]). Not run.

## Evidence

`attacks/round30-structure/01-bounded-depth.md` Proposition 3.3, Corollary 3.3a.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct after fix by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): Proposition and the $(7,2)$ case re-derived. Statement fix before the first build (wording; the hypothesis flat $H$ is not unique): old "with $H_1=H_2=H$ equal to $A$ or a hyperplane coset of $A$, ..., and no further terms, with $\bar\delta=$", new "with $H_1=H_2$ equal to $A$ or a hyperplane coset of $A$, ..., and no further terms, and, taking $H:=H_1$ (which satisfies the hypothesis), $\bar\delta=$". Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Correct. Level relations re-derived digit by digit; cancellation, flat count and $r$ bound hold; only $(a,b,c)=(2,3,0)$ survives at $(7,2)$; $H_1=\emptyset$ leaves at most $4$ flats; relation (2) gives the agreement set. |
- 2026-10-30 Round 36: uses level relations (0) to (2) only, which are (L0) to (L2) of S4200. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Takes the definition of $\rho_2$ only, which stands in S4230; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
