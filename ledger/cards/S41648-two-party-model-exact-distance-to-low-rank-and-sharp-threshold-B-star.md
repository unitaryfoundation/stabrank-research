---
id: S41648
aliases: [S41648]
kind: theorem
title: two-party model at exponentially small radius - distance from psi_lambda^N to rank at most sum_(k<=K) binom(N,k) is Pr[Bin(N,lambda) > K]^(1/2), and rank c^N is reached at radius 2^(-BN) exactly for B below B* = half the relative entropy D(kappa_c, lambda)
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41640]
related: [S41575, S41583, S41643, S41650, S41651, S41658]
proofs: [attacks/round64-spectral-point/12-tiny-radius-spectral.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [two-party-model, Schmidt-rank, robust-regularisation, approximate-rank, countermodel, round64]
lean:
statement_sha: d9eaca941627d272
---

## Statement

Let $0<\lambda\le\frac12$, $\psi_\lambda=\sqrt\lambda\,|00\rangle+\sqrt{1-\lambda}\,|11\rangle$, and $P_N=\psi_\lambda^{\otimes N}$ regarded as a bipartite vector ($N$ qubits at each party), with $\mathrm{rank}$ the Schmidt rank and $\|\cdot\|$ the Hilbert norm. For $0\le K\le N$ and $r_K=\sum_{k\le K}\binom Nk$:
$$\min\{\|U-P_N\|:\ \mathrm{rank}(U)\le r_K\}=\Pr[\mathrm{Bin}(N,\lambda)>K]^{1/2}.$$
For $1<c<2$ let $\kappa_c\in(0,\frac12)$ be defined by $h(\kappa_c)=\log_2c$ ($h$ the binary entropy) and $D(\kappa\|\lambda)=\kappa\log_2\frac\kappa\lambda+(1-\kappa)\log_2\frac{1-\kappa}{1-\lambda}$. Then
$$\lim_{N\to\infty}-\frac1N\log_2\min\{\|U-P_N\|:\ \mathrm{rank}(U)\le c^N\}=B^*(\lambda,c):=\begin{cases}\frac12D(\kappa_c\|\lambda)&\kappa_c>\lambda,\\0&\kappa_c\le\lambda.\end{cases}$$
This is the two-party analogue, with the Schmidt rank in place of $\phi$, of the rate of the distance $d_N(\psi_\lambda,c)$ of [[S41640]].

## Description

What it says. In the two-party model (the only spectral point is the Schmidt rank; "free" vectors on $n+n$ qubits are those of rank at most $c^n$, so the free rank of $P_N$ is at least $(2/c)^N$ exactly as in the Liu-Zhou argument), a witness with a skew Schmidt spectrum is a countermodel to robustness at constant radius, and at radius $2^{-BN}$ exactly for $B<B^*$. A large $B$ restores robustness.

Proof. The squared Schmidt coefficients of $P_N$ are $\lambda^k(1-\lambda)^{N-k}$ with multiplicity $\binom Nk$, nonincreasing in $k$; Eckart-Young in the Hilbert-Schmidt norm gives the first formula. The limit follows from $r_K\le2^{Nh(K/N)}$, $\binom NK\ge2^{Nh(K/N)}/(N+1)$ and the Chernoff bounds for the binomial tail.

Consequences (Corollary 3.2 of the pointer; $\chi_c$ the least number of free vectors with a given sum).

1. If $B<B^*(\lambda,c)$, then for all large $N$ a single free vector lies within $2^{-BN}$ of $P_N$: exact free rank at least $(2/c)^N$, approximate free rank 1.
2. If $\rho c<2$ and $B>B^*(\lambda,\rho c)$, then for all large $N$ every $U$ with $\chi_c(U)<\rho^N$ has $\|U-P_N\|>2^{-BN}$. For $B>\frac12\log_2(1/\lambda)$ every $U$ within $2^{-BN}$ has full rank $2^N$ (Weyl).
3. No uniform $B$: $B^*(\lambda,c)\ge\frac12\kappa_c\log_2(1/\lambda)-\frac12\to\infty$ as $\lambda\to0$. For every fixed $B$ some witness above the cap is not robust at radius $2^{-BN}$.
4. At $\lambda=\frac12$ the distance to rank at most $r$ is $(1-r2^{-N})^{1/2}$: robust at constant radius.

What it is for. It answers, in the one model where everything is computable, the question behind [[S41575]] at small radius: the gap survives for one witness once $B$ is large, the optimal approximants are typical-subspace truncations with a fixed exponential error rate, and $B$ must depend on the witness. The stabilizer analogue of the truncation is [[S41651]]. It is consistent with the general statement that robustness at exponentially small radius is a property of the orbit ([[S41643]]): the maximally entangled point and the skew points of one orbit differ in $B$ only.

Limits. A model, not a statement about stabilizer rank. The free set is closed under tensor products and local maps but not under entrywise products.

## Evidence

`attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Section 3.1 (Theorem 3.1, Corollary 3.2).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (round 64, wave 2, proposed id kept). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim B5: Theorem 3.1 Correct (Eckart-Young plus binomial tail bounds, both limits legitimate, the case $\lambda=\frac12$ done directly), Corollary 3.2 Correct. Standard large deviations; no novelty claimed.
