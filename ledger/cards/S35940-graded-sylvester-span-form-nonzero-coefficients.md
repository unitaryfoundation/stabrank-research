---
id: S35940
aliases: [S35940]
kind: lemma
title: graded Sylvester, span form of S33090 - for a decomposition with all coefficients nonzero, sum of the Schmidt ranks of the terms is at least dim U_A + dim U_B - Schmidt rank of the target
status: proved
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S33090]
assumes: []
concludes: []
related: [S0317, S33091, S35903]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md, attacks/round54-second-layer/05-referee-04.md]
referees: []
superseded_by:
tags: [operator-picture, linear-algebra, Schmidt-rank, bipartition, round54]
lean:
statement_sha: 8f9fe68db83e0e45
---

## Statement

Let $[n]=A\sqcup B$, let $v=\sum_{s\in T}c_ss$ with $T$ a finite set of stabilizer states and $c_s\ne0$ for every $s\in T$, let $X_s$ be the amplitude matrix of $s$ across $A|B$ (rows indexed by $B$, columns by $A$), $2^{r_s}=\operatorname{rank}X_s$, $U_B=\sum_{s\in T}\operatorname{range}X_s$ and $U_A=\sum_{s\in T}\operatorname{range}X_s^\dagger$. Then $\sum_{s\in T}2^{r_s}\ge\dim U_A+\dim U_B-\operatorname{rank}\bigl(\sum_{s\in T}c_sX_s\bigr)$.

## Description

Corrected form of the proposed card S35904 (round 54 line 04, Lemma 5), which omitted $c_s\ne0$ and is false without it: for $|A|=|B|=2$, $v=|0000\rangle=1\cdot|0000\rangle+0\cdot|\Phi_2\rangle_{A_1B_1}|\Phi_2\rangle_{A_2B_2}$ (two Bell pairs across the cut) gives $5$ on the left and $4+4-1=7$ on the right. Proof: factor $c_sX_s=Q_sP_s^\dagger$ with $Q_s,P_s$ of full column rank $2^{r_s}$ (possible as $c_s\ne0$), concatenate to $\sum_sc_sX_s=QP^\dagger$ with inner dimension $\sum_s2^{r_s}$, $\operatorname{rank}Q=\dim U_B$, $\operatorname{rank}P=\dim U_A$, and apply Sylvester's rank inequality.

This is the first step of the proof of the refereed [[S33090]]; S33090 then uses $\dim U_A\ge\chi(\mathrm{Col}_A v)$ (the spaces are spanned by stabilizer states and contain the column spaces of the target). The span form is formally stronger but adds no known bound: for $W_m\otimes W_m$ it gives rank mass $\ge2\lceil m/2\rceil-1$, as S33090 and [[S0317]] do. For product decompositions $\dim U_A,\dim U_B\le|T|$, so a lower bound on $\dim U_A+\dim U_B$ is equivalent, up to a factor $2$, to the same lower bound on $|T|$.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 1.2, Lemma 5 (proof valid under $c_s\ne0$); `attacks/round54-second-layer/05-referee-04.md`, verdict on S35904 (counterexample and correction).

## History

- 2026-11-22 created in round 54 by the referee of line 04 (file 05), correcting the proposed card S35904, which should not be adopted.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
