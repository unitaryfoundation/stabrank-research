---
id: S36590
aliases: [S36590]
kind: theorem
title: survival cap - a random stabilizer state survives every nonzero stabilizer map with probability above 0.419, so O(n) random states meet every survival count of bounded complexity with values at most 4n
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S35500, S32800, S32941, S35780, S36173, S1125]
proofs: [attacks/round55-beyond-linear/04-global-count.md]
referees: [attacks/round55-beyond-linear/05-referee-04.md]
superseded_by:
tags: [barrier, second-layer, survival-count, random-stabilizer, round55]
lean:
statement_sha: 9fb4e8945a494eb7
---

## Statement

Let $c_*=\prod_{k\ge1}(1+2^{-k})^{-1}>0.419$. (a) For every stabilizer state $\theta$ on $q$ qubits and $\Phi$ uniform among $q$-qubit stabilizer states, $\Pr[\langle\theta|\Phi\rangle\ne0]\ge c_*$. (b) Let $\mathcal M(k_0,k_1)$ be the maps $\mathcal L=\langle\beta|_X\circ\Pi$ on $n$ qubits, $\beta$ a stabilizer bra on at most $k_1$ qubits of $X$ tensored with single-qubit stabilizer bras on the rest of $X$, $\Pi$ a product of at most $k_0$ commuting Pauli projectors $\frac12(I+P)$. Every nonzero $\mathcal L\in\mathcal M(k_0,k_1)$ has $\Pr[\mathcal L\Phi\ne0]\ge c_*$. (c) For $n\ge10$ and $K\ge(20+14k_0)n+14k_0+10k_1\ln(n+1)+7k_1^2+21k_1+1$ there is a multiset of $K$ stabilizer states on $n$ qubits such that every nonzero $\mathcal L\in\mathcal M(k_0,k_1)$ is nonzero on at least $K/5\ge4n$ of them, and at least $0.3K$ of them have full support.

## Description

(a) Clifford invariance and the full-support fraction $2^{q(q+3)/2}/(2^q\prod_{k\le q}(2^k+1))$. (b) Pick a basis state $y$ on $X^c$ with $\Pi(\beta\otimes y)=\kappa\theta\ne0$; then $\langle y|\mathcal L\Phi\rangle=\bar\kappa\langle\theta|\Phi\rangle$. (c) Union bound over at most $7^n(n+1)^{k_1}2^{k_1^2+3k_1}2^{(2n+2)k_0}$ maps with Chernoff, $D(0.2\|0.419)>0.107$. Consequence: every *survival count* (an average of "at least $v(\mathcal L)$ terms survive $\mathcal L$", true for decompositions since $\mathcal L$ sends stabilizer states to multiples of stabilizer states or $0$) with non-inductive values $v\le4n$ is satisfied by $O(n)$ states, whatever the target: rows, pattern counts and block reach S35500, reach, the bra counts of [[S32800]] and [[S32941]] ($k_1=3$), coordinate restrictions of S35780. Dimension sums are met too (full-support members).

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 1.1 (Lemmas 1, 2, Theorem 1).

## History

- 2026-11-22 created in round 55 by line 04.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
