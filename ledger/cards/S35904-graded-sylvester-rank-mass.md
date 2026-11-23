---
id: S35904
aliases: [S35904]
kind: lemma
title: graded Sylvester - for every decomposition the Schmidt-rank mass sum 2^(r_s) is at least dim U_A + dim U_B - rank of the target across the cut
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001]
assumes: []
concludes: []
related: [S0317, S35902, S35903]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: []
superseded_by: S35940
tags: [operator-picture, linear-algebra, W-state, round54]
lean:
statement_sha: ff0f58863364e13b
---

## Statement

Let $v=\sum_{s\in T}c_ss$ be a stabilizer decomposition of a vector on $A\cup B$, $X_s$ the amplitude matrix of $s$ across $A|B$ (rows indexed by $B$), $2^{r_s}=\operatorname{rank}X_s$, $U_B=\sum_s\operatorname{range}X_s$ and $U_A=\sum_s\operatorname{range}X_s^\dagger$. Then $\sum_{s\in T}2^{r_s}\ge\dim U_A+\dim U_B-\operatorname{rank}\bigl(\sum_sc_sX_s\bigr)$.

## Description

This is the norm-free graded inequality: all Schmidt grades at once, with weights $2^{r_s}$. It is requested by task (2) of round 54 line 04. The proof is the Sylvester rank inequality applied to the concatenated rank factorizations $c_sX_s=Q_sP_s^\dagger$. For $W_m\otimes W_m$ it reads $\sum_s2^{r_s}\ge\dim U_A+\dim U_B-1$. The only span bound available is $\dim U_A\ge\chi(W_m)=\lceil m/2\rceil$, since $W_m\in U_A$ and $U_A$ is spanned by stabilizer Schmidt vectors, so it reproduces the additive bound $m-1$ of [[S0317]]. For product decompositions it is exactly $N\ge\dim U_A+\dim U_B-1$. A superlinear lower bound on the span of the factors of a product decomposition of $W_m\otimes W_m$ would therefore give the product case of the sub-goal named in the proof file, Section 2.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 1.2, Lemma 5.

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); deprecated in favour of S35940 (referee).
