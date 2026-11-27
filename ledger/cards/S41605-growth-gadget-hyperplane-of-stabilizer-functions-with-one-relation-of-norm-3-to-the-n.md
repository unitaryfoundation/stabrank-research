---
id: S41605
aliases: [S41605]
kind: proposition
title: growth gadget - 2^d - 1 stabilizer functions on d qubits whose only relation has l1-norm 3^(n+1) - 3 with n = 2^(d-2), so a point mass is at sup distance 1/(3^(n+1) - 3) from their span and the Gram matrix with the point mass has smallest eigenvalue at most 2/(3(9^n - 1))
status: refereed
priority: archived
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001]
related: [S41583, S41585, S41604, S41606, S41600, S41668, S41579]
proofs: [attacks/round64-spectral-point/10-short-relations.md]
referees: [attacks/round64-spectral-point/32-referee-lines-10-11.md]
superseded_by:
tags: [stabilizer-states, relation-lattice, Gram-matrix, conditioning, near-miss, barrier, round64]
lean:
statement_sha: 7dacbc4762ef16a9
---

## Statement

A *stabilizer function* on $\mathbb F_2^d$ is the unnormalised amplitude function of a stabilizer state ([[S0001]]), with values in $\{0,\pm1,\pm i\}$. Pairing: $\langle\lambda,f\rangle=\sum_x\lambda_xf(x)$ (bilinear).

Let $d\ge2$ and $n=2^{d-2}$. There are $R=2^d-1$ linearly independent stabilizer functions $s_1,\dots,s_R$ on $\mathbb F_2^d$, with span $W$, such that $W^\perp=\{\lambda:\langle\lambda,s_i\rangle=0\ \forall i\}=\mathbb C\lambda^0$, where $\lambda^0$ has positive integer entries, $\lambda^0_{a_1}=1$ at a point $a_1$, $\|\lambda^0\|_1=3^{n+1}-3$ and $\|\lambda^0\|_2^2=\frac32(9^n-1)$. Consequently:

1. every $\lambda\in W^\perp$ with Gaussian integer entries is a Gaussian integer multiple of $\lambda^0$, so every nonzero one has $\|\lambda\|_1\ge3^{n+1}-3$;
2. the point mass $\delta_{a_1}$, a stabilizer function, is not in $W$, and
$$\mathrm{dist}_\infty(\delta_{a_1},W)=\frac1{3^{n+1}-3},\qquad\mathrm{dist}_2(\delta_{a_1},W)=\Big(\tfrac32(9^n-1)\Big)^{-1/2};$$
3. the Gram matrix $G$ of the $2^d$ unit vectors $\delta_{a_1},s_1/\|s_1\|_2,\dots,s_R/\|s_R\|_2$ (linearly independent stabilizer states on $d$ qubits) has $\lambda_{\min}(G)\le\dfrac2{3(9^n-1)}$.

## Description

The family. Split $\mathbb F_2^d$ into the $n$ cosets $F_t=\{a_t,b_t,c_t,d_t\}$ of $\langle e_1,e_2\rangle$, $d_t=a_t+e_1+e_2$. On each take $f_t=\delta_{a_t}+\delta_{b_t}+\delta_{c_t}-\delta_{d_t}$ (a sign $(-1)^{t_1t_2}$ on the flat), $p_t=\delta_{a_t}-\delta_{b_t}$, $p'_t=\delta_{a_t}-\delta_{c_t}$, and add the links $\delta_{d_t}-\delta_{a_{t+1}}$, $t<n$: $3n+(n-1)=2^d-1$ functions. A functional kills $p_t,p'_t$ iff $\lambda_{a_t}=\lambda_{b_t}=\lambda_{c_t}$, and then kills $f_t$ iff $\lambda_{d_t}=3\lambda_{a_t}$: the gadget multiplies by 3. So $\lambda^0=3^{t-1}$ on $a_t,b_t,c_t$ and $3^t$ on $d_t$. The sup distance is the equality case of the Holder bound $\|g-z\|_\infty\ge|\langle\lambda,z\rangle|/\|\lambda\|_1$ for a one-dimensional annihilator with nonzero entries; the $\ell_2$ distance is $1/\|\lambda^0\|_2$ because $\lambda^0$ is real; item 3 is the test vector of $\delta_{a_1}$ minus its projection. Smallest case $d=2$: $\lambda^0=(1,1,1,3)$, nearest point $\delta_{00}-\frac16\mathbf 1=\frac16f+\frac13p+\frac13p'$.

What it says.

- Stabilizer structure does not make relation lattices short. Padding by $\delta_0$ on $m-d$ further coordinates (Corollary 6.2 of the pointer) gives $R<8Cm$ stabilizer functions on $\mathbb F_2^m$ whose relation lattice needs a generator of norm $3^{Cm}$; with $R\approx m^2$ the norm is $3^{m^2/4}$. So "the relation lattice is generated over $\mathbb Q$ by relations of norm $2^{O(m)}$", the strong form of the sufficient condition recorded in [[S41583]], is false, and with it every strategy that bounds the last successive minimum or shows that integer targets cannot be approached. The weak form (one short relation that does not kill $\tau_m$) is not refuted for $R<2^{c'm}$.
- A stabilizer state can be $3^{-\Omega(R)}$-close to the span of $R$ others without lying in it, with bounded coefficients: the nearest point has coefficient $\ell_1$-norm below 2 in the unnormalised functions (referee). This is ill-conditioning at bounded extent; a rank-extent or stabilizer-fidelity argument does not see it.
- Gram conditioning decays exponentially: the chain works for any number $n$ of disjoint flats, giving $4n$ independent stabilizer states with $\lambda_{\min}\le\frac2{3(9^n-1)}$. This refutes [[S41668]].

What it does not say. It does not refute TE ([[S41583]]): in the padded family $W$ lives on a subcube, $\mathrm{dist}_\infty(\tau_m,W)=1$, and short unbalanced relations $\delta_x$ exist off the subcube. Nothing follows for the Gram matrix of the $R$ functions without the point mass. The family has $R$ close to the number of points; the regime $R<2^{c'm}$ of arbitrary terms is not touched. The companion near miss for $\tau_d$ itself is [[S41606]].

## Evidence

`attacks/round64-spectral-point/10-short-relations.md`, Section 6 (growth gadget, Proposition 6.1, Corollary 6.2, Lemma 5.3). Nearest point in the basis for general $d$, the $\ell_2$ distance and the Gram bound: `attacks/round64-spectral-point/32-referee-lines-10-11.md`, Sections A4.3 and A4.4. The same Gram bound was derived independently in `attacks/round64-spectral-point/31-referee-lines-12-13.md`, Section A3.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/10-short-relations.md` (round 64, wave 2, proposed id kept; Proposition 6.1, with Corollary 6.2 in the Description). Referee `attacks/round64-spectral-point/32-referee-lines-10-11.md`, claim A4: Correct, $d=2$ written out. The $\ell_2$ distance, the Gram bound of item 3 and the remark on bounded coefficients are the referee's additions (A4.4), included in the Statement as the referee proposed. Novelty unchecked.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
