---
id: S39064
aliases: [S39064]
kind: theorem
title: transfer barrier - T^(x k), k = O(log m), has contraction norm, fidelity, extent and Pauli 4-norm no better than W_m, so base-uniform scalar growth laws give chi(T^N) >= 2^(c sqrt N)
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S39060, S39062]
assumes: []
concludes: []
related: [S39063, S0006, S0023, S38190]
proofs: [attacks/round59-bk-star/12-large-m-scalars.md]
referees: [attacks/round59-bk-star/15-referee-12.md]
superseded_by:
tags: [barrier, T-state, fidelity, extent, circularity, NORM-BASED]
lean:
statement_sha: 5ada889d5f4d9eee
---

## Statement

Let $c_T=\log_2(1/\cos^2\frac\pi8)$. For $m\ge3$, let $k(m)$ be the larger of $\lceil\log_2(\frac{4m}9)/c_T\rceil$ and $\lceil\log_2(\frac{m^3}{7m-6})/\log_2\frac43\rceil$, and put $\phi_m=T^{\otimes k(m)}$. Write $P_4(\phi)=2^{-n}\sum_P\langle\hat\phi|P|\hat\phi\rangle^4$ for $\phi$ on $n$ qubits. Then:
- (i) $\nu(\phi_m)^2\le\frac9{4m}=\nu(W_m)^2$, $F(\phi_m)\le F(W_m)$, $\xi(\phi_m)\ge\frac{4m}9$, and $P_4(\phi_m)\le P_4(W_m)$.
- (ii) Suppose there are $\delta,\epsilon>0$ and $m_0$ such that for all $m\ge m_0$ and all vectors $\phi,\Psi$: if $\nu(\phi)^2\le\frac9{4m}$, $F(\phi)\le\frac9{4m}$, $\xi(\phi)\ge\frac{4m}9$, $P_4(\phi)\le\frac{7m-6}{m^3}$ and $\chi(\Psi)<m^{2+\epsilon}$, then $\chi(\phi\otimes\Psi)\ge(1+\delta)\chi(\Psi)$. Then there are $c>0$ and $N_0$ with $\chi(T^{\otimes N})\ge2^{c\sqrt N}$ for all $N\ge N_0$.

## Description

NORM-BASED.

(i) is S39060(iii) with $\xi\ge1/F$, and $P_4(T^{\otimes k})=(\frac34)^k$ against $P_4(W_m)=\frac{7m-6}{m^3}$ (S39062(d)). Note $k(m)\approx4.38\log_2m$.

(ii) Apply the hypothesis with $\phi=\phi_m$ and $\Psi=T^{\otimes ik}$.
- Since $n\mapsto\chi(T^{\otimes n})$ is nondecreasing, $\chi(T^{\otimes(i+1)k})\ge\min\{(1+\delta)\chi(T^{\otimes ik}),m^{2+\epsilon}\}$.
- After $s=\lceil(2+\epsilon)\log_2m/\log_2(1+\delta)\rceil$ steps the cap is reached at $sk=O(\log^2m)$ qubits.
- Choose $m$ maximal with $s(m)k(m)\le N$.

Meaning:
- Scalar-wise, what a large W block buys is what $\Theta(\log m)$ T-gates buy. Ranks differ: $\chi(\phi_m)=O(m^{1.74})$ by S0006, against $\chi(W_m)=\lceil m/2\rceil$.
- A growth law whose only W-input is these pinned scalars, and which is uniform over the base $\Psi$, implies a $2^{\Omega(\sqrt N)}$ lower bound for $T$. That is far beyond the goal S0023, and circular as a route to it.
- A viable law must restrict the base to the W-tower or use W-structure beyond these scalars. On the tower, S39063(b) shows the scalars contribute only a known factor.

Not covered: laws whose hypothesis also asks $\Pr_\sigma[\sigma\perp\phi]\le\frac cm$. The orthogonality probability of $T^{\otimes k}$ is not computed (it is $0$ for $k=1$). Known kill laws do not need it (S39062(a)).

## Evidence

`attacks/round59-bk-star/12-large-m-scalars.md` §1.5 (Theorem Q).

## History

- 2026-11-23 created in round 59 (wave 2, line 12).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/15-referee-12.md (fixes listed there).
