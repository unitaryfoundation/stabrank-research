---
id: S41165
aliases: [S41165]
kind: theorem
title: Stabilizer Renyi-2 / Gowers-U3 functional Psi_2(|f>) - exact 4-copy Bell projector formula, 3-fold self-dual convolution law, single-Pauli splitting monotonicity, and unconditional rank bound
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2301, S4391]
assumes: []
concludes: []
related: [S0023, S2305, S39565, S41001, S41166, S41167, S41168]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [pauli-spectrum, gowers-u3, bell-projector, stabilizer-renyi, fidelity, extent, NORM-BASED, round62]
lean:
statement_sha: 5a0a344b3c2ecc85
---

## Statement

For every $n\ge1$ and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$ (with $L^2(\mathbb F_2^n,\mathrm{unif})$ function $f(x):=2^{n/2}\langle x|f\rangle$), define
$$\Psi_2(|f\rangle)\ :=\ \frac1{2^n}\sum_{a,b\in\mathbb F_2^n}|\langle f|X^aZ^b|f\rangle|^4\ =\ \|f\|_{U^3}^8.$$
Then:

1. *(4-copy Bell projector and basic properties):* With $P_{a,b}:=i^{a\cdot b}X^aZ^b$ (Hermitian), $\{P_{a,b}^{\otimes 4}:a,b\in\mathbb F_2^n\}$ is an abelian stabilizer group of order $4^n$ with all $+1$ signs; letting $P_{\mathcal B_n}=4^{-n}\sum_{a,b}P_{a,b}^{\otimes 4}$ be the orthogonal projector onto its stabilizer code $\mathcal B_n\subseteq(\mathbb C^2)^{\otimes 4n}$, we have $\Psi_2(|f\rangle)=2^n\|P_{\mathcal B_n}|f\rangle^{\otimes 4}\|_2^2$. Moreover, $\Psi_2$ is Clifford-invariant, multiplicative on tensor products, satisfies $\Psi_2(|\sigma\rangle)=1$ for all $|\sigma\rangle\in\mathrm{Stab}_n$, $\Psi_2(|T\rangle^{\otimes n})=(3/4)^n$, $F_S(|f\rangle)^4\le\Psi_2(|f\rangle)\le1$, and $\Psi_2(|f\rangle)\ge\frac2{D+1}$ whenever $|f\rangle$ lies in a stabilizer code of dimension $D$.
2. *(Exact 3-fold self-dual convolution and additive-energy law):* Putting $E_f(x):=|\langle f|P_x|f\rangle|^2$ ($x\in\mathbb F_2^{2n}$),
   $$\sum_{x,y\in\mathbb F_2^{2n}}E_f(x)E_f(y)E_f(x+y)\ =\ 2^n\sum_{w\in\mathbb F_2^{2n}}E_f(w)^3\ \ge\ 4^n\Psi_2(|f\rangle)^2.$$
3. *(Single-Pauli splitting monotonicity):* For every Hermitian signed Pauli $g\in\mathcal P_n$ with $P_g=\frac{I+g}2$ and $Q_g=\frac{I-g}2$,
   $$\Psi_2(|f\rangle)\ \ge\ \|P_gf\|^8\Psi_2\Big(\frac{P_gf}{\|P_gf\|}\Big)+\|Q_gf\|^8\Psi_2\Big(\frac{Q_gf}{\|Q_gf\|}\Big)$$
   (taking $0^8\cdot\Psi_2(\cdot):=0$ when a projection vanishes).
4. *(Unconditional rank lower bound, NORM-BASED):* Every unit vector $|f\rangle$ with $\chi(|f\rangle)\le s$ ($s\ge1$) satisfies $\Psi_2(|f\rangle)\ge F_S(|f\rangle)^4\ge 2^{-8\sqrt2\sqrt{s\log_2(2s)}}$.

## Description

NORM-BASED (for Clause (4); Clauses (1)--(3) are elementary). Introduces the Clifford-invariant, multiplicative, degree-$4$ polynomial functional $\Psi_2(|f\rangle)=2^n\|P_{\mathcal B_n}|f\rangle^{\otimes 4}\|_2^2=\|f\|_{U^3}^8$ (second stabilizer Renyi / Bell-difference collision probability) into the ledger as the smooth polynomial relaxation of stabilizer fidelity $F_S(|f\rangle)$ and extent $\xi(|f\rangle)$:
- Clause (1) establishes exact equivalence with the $4$-copy Bell code projector $P_{\mathcal B_n}$, exact evaluation $\Psi_2(T^{\otimes n})=(3/4)^n$, the lower bound $\Psi_2\ge F_S^4$ via Parseval + Cauchy--Schwarz in the eigenbasis of an optimal stabilizer state, and the code-dimension floor $2/(D+1)$.
- Clause (2) derives the exact 3-fold symplectic convolution identity via self-duality $\widehat{E_f}=2^nE_f$ and Fourier inversion, linking $\Psi_2$ directly to additive energy of $E_f$ on $\mathbb F_2^{2n}$ (the algebraic input to Bell-difference sampling / PFR).
- Clause (3) proves monotonicity under single-Pauli projection using $(u+v)^4+(u-v)^4\ge 2u^4+2v^4$.
- Clause (4) gives the unconditional $\gamma=\frac12+o(1)$ lower bound via [[S4391]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.6 (Theorem 6).

## History

- 2026-11-25 created in round 62 by line 20.
