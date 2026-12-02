---
id: S42217
aliases: [S42217]
kind: theorem
title: reduction - EXT_lin (S42216) implies S41800 at every constant error, via the fidelity bound F(w) >= (1-delta^2) 2^(-theta' n) for states of approximate rank at most n^(2+eps)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-linear-extent
uses: [S0001, S0040, S2301]
assumes: [S42216]
concludes: [S41800]
related: [S2305, S41811, S42206]
proofs: [attacks/auto-S42216-linear-extent/README.md#01-reductions, "literature: Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Simulation of quantum circuits by low-rank stabilizer decompositions, Quantum 3, 181 (2019), arXiv:1808.00128 (stabilizer fidelity of products of single-qubit states is multiplicative, so F(T^n) = cos^(2n)(pi/8))"]
referees: [attacks/auto-S42216-linear-extent/referees.md#02-referee-s42217-a, attacks/auto-S42216-linear-extent/referees.md#03-referee-s42217-b]
superseded_by:
tags: [reduction, extent, rank-extent, T-state, approximate-rank, NORM-BASED]
lean:
statement_sha: 04d1443fa423b507
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$. If Conjecture EXT_lin ([[S42216]]) holds with constants $\epsilon>0$ and $\theta'<\theta$, then for every fixed $0\le\delta<1$ and all sufficiently large $n$: (i) every unit vector $w\in(\mathbb C^2)^{\otimes n}$ with $\chi_\delta(w)\le n^{2+\epsilon}$ has stabilizer fidelity $F(w)\ge(1-\delta^2)\,2^{-\theta'n}$; (ii) $\chi_\delta(T^{\otimes n})>n^{2+\epsilon}$. In particular EXT_lin implies [[S41800]].

## Description

Proof (`01-reductions.md`, Lemmas 1 and 2, Theorem A). NORM-BASED.
1. By [[S0040]], an approximant $v=P_\Sigma w$ in a span of $\chi_\delta(w)$ stabilizer states has $|\langle\hat v,w\rangle|^2\ge1-\delta^2$.
2. Every decomposition $\hat v=\sum_ic_is_i$ gives $|\langle\hat v,w\rangle|\le(\sum_i|c_i|)\sqrt{F(w)}$. Taking the infimum gives $1-\delta^2\le\xi(\hat v)F(w)\le2^{\theta'n}F(w)$.
3. For $T^{\otimes n}$, (ii) uses $F(T^{\otimes n})\le2^{-\theta n}$. This is the nontrivial half of multiplicativity (Bravyi et al. 2019, Prop. 1), the same input as [[S2305]](3) and [[S42206]]. Since $\theta'<\theta$, $2^{(\theta-\theta')n}\le1/(1-\delta^2)$ fails for $n>\max(n_0,\log_2(1/(1-\delta^2))/(\theta-\theta'))$, where $n_0$ is the threshold of EXT_lin.

This is the argument of [[S2305]](2), with the qubit-dependent bound of EXT_lin in place of $\mathcal S(k)$, and of [[S41811]] with a weaker hypothesis. No error reduction is needed.

Part (i) holds for every state, not only for $T$ powers, and its threshold $n_0$ does not depend on $\delta$. By norm duality, $\xi(\hat v)=\max_w|\langle\hat v,w\rangle|^2/F(w)$, so (i) for all $\delta$ at once is equivalent to EXT_lin itself, in the form $\mathrm{cap}_k(w)\le2^{\theta'n}F(w)$ with $k=\lfloor n^{2+\epsilon}\rfloor$ (referee A). The only loss in the reduction is therefore the choice $w=T^{\otimes n}$.

## Evidence

`attacks/auto-S42216-linear-extent/README.md#01-reductions`.

## History

- 2026-12-02 created by agent E (claim S42216, pull request 75).
- 2026-12-02 refereed: Correct by two independent fresh-context referees (`02-referee-S42217-A.md`, `03-referee-S42217-B.md`); two referees because it concludes a goal. Both have only wording issues: the threshold in (ii) also needs $n\ge n_0$; step 2 of the Description takes $\Lambda_S$ only after the infimum; the upper bound on $F(T^{\otimes n})$ is the hard half of multiplicativity; and the duality remark. All are fixed in the Description. Referee A notes that (i) for all $\delta$ is equivalent to EXT_lin.
