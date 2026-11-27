---
id: S41668
aliases: [S41668]
kind: conjecture
title: Conj PC_gamma (REFUTED) - every linearly independent family of R stabilizer states has smallest Gram eigenvalue at least exp(-R^gamma) for some gamma < 1/2
status: refuted
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001]
related: [S41605, S41671, S41673, S41583, S0023, S2305]
proofs: []
referees: []
superseded_by:
tags: [Gram-matrix, conditioning, stabilizer-states, refuted, round64]
lean:
statement_sha: 8674ea797b993b15
---

## Statement

For $R\ge1$ let $\Lambda(R)$ be the infimum of $\lambda_{\min}(G)$ over all linearly independent families $\hat s_1,\dots,\hat s_R$ of stabilizer states (unit vectors, on any number of qubits), where $G=(\langle\hat s_i,\hat s_j\rangle)_{i,j\le R}$ is the Gram matrix. There is $\gamma<\frac12$ such that $\Lambda(R)\ge\exp(-R^\gamma)$ for all $R\ge1$.

## Description

False. $\Lambda(R)$ decays exponentially: $\Lambda(R)\le\frac2{3(9^{\lfloor R/4\rfloor}-1)}\approx e^{-0.549R}$. So the statement fails for every $\gamma<1$ (also with any constant in the exponent, and also in the strong form PC, $\Lambda(R)\ge R^{-C}$).

Why it was stated. It was the conditioning lead of line 13 of round 64. With the stabilizer fidelity $F^m$ of $T^{\otimes m}$, an approximant $g=\sum_ic_i\hat s_i$ within $\delta$ of $T^{\otimes m}$ has $\lambda_{\min}(G)\le\frac{(1+\delta)^2}{(1-\delta)^2}RF^m$ (condition N2(a) of the pointer), so PC$_\gamma$ with $\gamma<\frac12$ would have given $\chi_\delta(T^{\otimes m})\ge(c_\delta m)^{1/\gamma}$, the approximate form of [[S0023]] (Proposition 5.3 of the pointer; the implication is correct, its hypothesis is false, so the proposition is vacuous). With the true decay of $\Lambda$ the same argument gives only $R=\Omega(m)$.

What survives. $\Lambda(R)>0$ and it does not depend on the number of qubits (Remark 5.4 of the pointer, not refereed). The inequality $\varrho(W)\ge\lambda_{\min}(G)\xi^n$ of [[S41671]] stays true but is useless. The remaining lead is not a conditioning statement for $G$ alone but an alignment statement specific to $T$ ([[S41673]]): for an approximant the bottom of the spectrum of $G$ must be aligned with the overlap vector (N2(b) of the pointer), and the counterexample below has nothing to do with $T$.

Do not reuse: "best construction $\Lambda(R)\le\pi^2/2R^2$" and "nothing goes below $R^{-2}$" in the pointer are withdrawn by the referee.

## Evidence

Counterexample (referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, Section A3, from the growth gadget of `attacks/round64-spectral-point/10-short-relations.md`, Section 6; carded as [[S41605]]).

On a 2-flat $\{a,b,c,d\}$ of $\mathbb F_2^d$ the functions $f=\delta_a+\delta_b+\delta_c-\delta_d$, $p=\delta_a-\delta_b$, $p'=\delta_a-\delta_c$ are stabilizer functions, and a functional $\lambda$ kills all three if and only if $\lambda_a=\lambda_b=\lambda_c$ and $\lambda_d=3\lambda_a$. Take $n$ disjoint flats $\{a_t,b_t,c_t,d_t\}$, $t\le n$ (any $d$ with $2^d\ge4n$), and add the links $\delta_{d_t}-\delta_{a_{t+1}}$, $t<n$. These $4n-1$ stabilizer functions span the hyperplane $W=\{g:\sum_x\lambda^0_xg(x)=0\}$ of the functions on the $4n$ points, with $\lambda^0=3^{t-1}$ at $a_t,b_t,c_t$ and $3^t$ at $d_t$. Since $\lambda^0$ is real,
$$\mathrm{dist}_2(\delta_{a_1},W)^2=\frac1{\|\lambda^0\|_2^2}=\frac1{\sum_{t\le n}(3\cdot9^{t-1}+9^t)}=\frac2{3(9^n-1)} .$$
Adding $\delta_{a_1}$ gives $R=4n$ linearly independent stabilizer states. For any Gram matrix $\lambda_{\min}(G)\le\mathrm{dist}(\hat s_i,\mathrm{span}_{j\ne i}\hat s_j)^2$ (test vector with $c_i=1$), so
$$\Lambda(4n)\le\frac2{3(9^n-1)} ,$$
and $\Lambda$ is nonincreasing (add an orthogonal state on a new qubit).

Smallest instance, $n=1$, two qubits: $\lambda^0=(1,1,1,3)$, squared distance $\frac1{12}$, and $\delta_a-\frac1{12}(1,1,1,3)=\frac14f+\frac13p+\frac13p'$. This already contradicts the Statement at $R=4$ for every $\gamma<\frac12$: $\frac1{12}<e^{-2}<\exp(-4^\gamma)$.

Independent confirmation: referee `attacks/round64-spectral-point/32-referee-lines-10-11.md`, Section A4.4, derives the same bound $\lambda_{\min}(G)\le\frac2{3(9^n-1)}$ for the family of [[S41605]] together with the point mass, and notes that the near miss has coefficient $\ell_1$-norm below 2, so it is not a rank-extent effect. Consistent with the lower bound $\lambda_{\min}\ge e^{-1}2^{-\sum_ik_i}$ of the pointer ($2^{k_i}$ the support sizes; here $\sum k_i=5n-1$).

Pointer for the conjecture and Proposition 5.3: `attacks/round64-spectral-point/13-adversary.md`, Section 5.

## History

- 2026-11-26 created as refuted from `attacks/round64-spectral-point/13-adversary.md` (round 64, wave 2, proposed id kept; proposed there as an open question). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim A3: Proposition 5.3 is a correct implication with a false hypothesis; lines 10 and 13 contradict each other on conditioning and line 10 is right. The proposed reduction card S41669 was dropped on the referee's advice. The remark on $R=4$ was added by the ledger editor from the referee's numbers.
