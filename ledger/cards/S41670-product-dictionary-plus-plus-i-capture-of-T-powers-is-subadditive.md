---
id: S41670
aliases: [S41670]
kind: theorem
title: product dictionary - R product states with factors plus and plus-i capture at most min(1, R F^m) of T^m, so any combination of them within delta needs at least (1 - delta^2) xi^m terms
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040]
related: [S41671, S41673, S41583, S41600, S2305]
proofs: [attacks/round64-spectral-point/13-adversary.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [T-state, approximate-rank, capture, product-states, sparsification, lower-bound, barrier, round64]
lean:
statement_sha: 2c232db9f07e8b62
---

## Statement

Let $\rho=2^{-1/2}$, $F=\cos^2(\pi/8)=\frac{1+\rho}2$, $\xi=1/F=4-2\sqrt2$, $u_0=|+\rangle$, $u_1=|{+i}\rangle$ and $u_A=\bigotimes_{j\le m}u_{A_j}$ for $A\in\{0,1\}^m$. For $\mathcal A\subseteq\{0,1\}^m$ with $|\mathcal A|=R\ge1$ let $W_{\mathcal A}=\mathrm{span}\{u_A:A\in\mathcal A\}$ and $\mathrm{cap}_{W_{\mathcal A}}(\psi)=\|P_{W_{\mathcal A}}\psi\|^2$. Then
$$\mathrm{cap}_{W_{\mathcal A}}(T^{\otimes m})\ \le\ \frac{F^m}{\mathbb E_{j\sim\mathrm{Bin}(m,1-\rho)}\max(R^{-1},2^{-j})}\ \le\ \min(1,\,R\,F^m).$$
Consequently, if some vector of $W_{\mathcal A}$ is within distance $\delta<1$ of $T^{\otimes m}$, then $R\ge(1-\delta^2)\,\xi^m$.

## Description

What it says. No combination of the product states $\{|+\rangle,|{+i}\rangle\}^{\otimes m}$, with arbitrary complex coefficients, beats sparsification of the extent-optimal decomposition $T^{\otimes m}=c^m\sum_A\zeta^{-|A|}u_A$ by more than a constant factor: capture is subadditive in this dictionary, although its Gram matrices are exponentially ill-conditioned. In the language of [[S41671]], every sub-family has $\varrho(W_{\mathcal A})\ge\xi^m$.

Proof. The vectors $u'_A=\zeta^{-|A|}u_A$ have the real Gram matrix $K(A,B)=\rho^{d(A,B)}$ ($d$ the Hamming distance), and $b_A=\langle u'_A,T^{\otimes m}\rangle$ does not depend on $A$, with $|b_A|^2=F^m$. So $\mathrm{cap}=F^m\max_\mu|\sum_A\mu(A)|^2/\mu^*K\mu$ over complex $\mu$ supported on $\mathcal A$. Expanding $K=\bigotimes_j(\rho J+(1-\rho)I)$ gives the sector decomposition $\mu^*K\mu=\mathbb E_U\|\mu_U\|_2^2$, where $U\subseteq[m]$ contains each coordinate independently with probability $1-\rho$ and $\mu_U$ is the marginal of $\mu$ on $U$. The marginal has the same total mass and at most $\min(R,2^{|U|})$ nonzero values, so $\|\mu_U\|_2^2\ge|\sum\mu|^2\max(R^{-1},2^{-|U|})$ by Cauchy-Schwarz. The second inequality uses $\mathbb E\,2^{-j}=(\rho+\frac{1-\rho}2)^m=F^m$. The proof does not use the stabilizer fidelity of $T^{\otimes m}$ as an input.

Refinement (pointer): $R\ge\frac{1-\delta^2}{2\delta^2}\,\xi^m\,\Pr[\mathrm{Bin}(m,1-\rho)\ge1+\log_2R]$, which is $(1-o(1))\frac{1-\delta^2}{2\delta^2}\xi^m$ in the relevant range of $R$. Equality cases: $R=1$ and $R=2^m$; at $m=2$, $\mathcal A=\{00,11\}$ the first bound is the exact capture $\frac43F^2$.

Equivalent form (Corollary 5.6 of the pointer): the problem in this dictionary is a quadrature problem on the cube, $\|g-T^{\otimes m}\|^2=|1-\hat\mu(\emptyset)|^2+\sum_{S\ne\emptyset}\kappa^{|S|}|\hat\mu(S)|^2$ with $\kappa=3-2\sqrt2$; signed and complex weights need as many nodes as positive ones.

What it is for. A restricted lower bound for the adversary of [[S41583]] and one of the proved cases of the subadditive-capture question [[S41673]]. It supersedes the weaker exponent $2^{\kappa m}$ of Theorem 5.5 of the pointer.

Limits. The argument needs an isometric model in which every dictionary element has a single-vector component in every sector while the target is flat in most sectors. It works for a local basis and fails for an overcomplete local dictionary (three or more vectors of $\mathbb C^2$) and for entangled stabilizer states (pointer, 5.7). For product stabilizer families in general, exponential bounds also follow from [[S41600]].

## Evidence

`attacks/round64-spectral-point/13-adversary.md`, Section 5 (Theorems 5.5 and 5.5', Corollary 5.6, 5.7).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/13-adversary.md` (round 64, wave 2, proposed id kept). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim A3 (Theorem 5.5'): Correct; the referee notes that the claim $\Pr[\mathrm{Bin}(m,1-\rho)\ge1+\log_2R]=1-o(1)$ in the refinement holds when $\log_2R\le(1-\rho)m-\omega(\sqrt m)$, which covers every $R$ near $\xi^m$. Novelty unchecked; lower bounds for decompositions into product stabilizer states are known by other means.
