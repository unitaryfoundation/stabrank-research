---
id: S33098
aliases: [S33098]
kind: proposition
title: code steps at W_a x W_b - R-side distance-2 configurations give gamma(a,b) >= gamma(a,b-m) + k; at a = 3, rate above 5/6 fails for infinitely many b
status: deprecated
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0301, S0350, S33190]
related: [S0363, S0364, S0366, S32960, S33096]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: []
superseded_by: S33193
tags: [W-state, lower-bound, row-step, barrier]
lean:
statement_sha: 356e3f5bd7bef79e
---

## Statement

Let $T$ be a finite set of stabilizer states whose span contains $\psi_{a,b}=W_a\otimes W_b$ (qubits $L\sqcup R$, $|R|=b$). (i) If there are $P\subseteq R$ with $|P|=m$, distinct $s_1,\dots,s_k\in T$ and pairwise commuting Hermitian Paulis $\sigma_i$ with $\sigma_is_i=\pm s_i$ whose $X$-parts span a space in which every nonzero vector has at least two ones in $P$, then $|T|\ge\gamma(a,b-m)+k$ ($\gamma(a,0)=0$). (ii) For every $m\ge7$ there are infinitely many $b$ such that no optimal decomposition of $\psi_{3,b}$ contains such data with $k=m-1$.

## Description

(i) is the proof of [[S33095]] with distance $2$: on $x_P=0$ the string $x+u_S$ has $R$-weight $\ge2$, so every nonidentity summand vanishes on $\psi_{a,b}$ and the image is $2^{-k}\psi_{a,b-m}$. The case $(2,1)$ is the row step $\gamma(a,b)\ge\gamma(a,b-2)+1$ ([[S0364]] supplies the term, [[S0363]] the floor; [[S0366]], [[S32960]]). (ii) Otherwise (i) with the even-weight code on $P$ gives $\gamma(3,b)\ge\gamma(3,b-m)+m-1$ for all large $b$, so $\lambda(3)\ge\frac{m-1}m>\frac56$, against $\lambda(3)\le\frac56$ ([[S0350]]). Calibration for [[S33096]]: multi-kill configurations of high rate do fail at the neighbouring target, so their existence for $\delta_{n,2}$ is a substantive statement.

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.8 (Proposition 7).

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S33193 (referee).
