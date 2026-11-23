---
id: S39062
aliases: [S39062]
kind: theorem
title: orthogonality probability and moments of order at most 3 are not W-inputs; Born-weighted RB |T| >= chi(Psi) + sum_t p^phi_t with no loss term, for every block state phi
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S38331]
assumes: []
concludes: []
related: [S38332, S38334, S38500, S38605, S38608, S39060, S39063]
proofs: [attacks/round59-bk-star/12-large-m-scalars.md]
referees: [attacks/round59-bk-star/15-referee-12.md]
superseded_by:
tags: [random-bras, RB, kill-law, moments, W-state, T-state, norm-based]
lean:
statement_sha: 6d76f959c416a78e
---

## Statement

Let $\phi\ne0$ be a vector on a block $C$ of $m$ qubits, $\Psi\ne0$ a vector on $R$, and $T$ a finite set of stabilizer states with $\phi\otimes\Psi\in\mathrm{span}\,T$. For $t\in T$ let $(L_t,\chi_t)$ be its signed $C$-local stabilizer group. Let $S$ be a uniformly random Lagrangian of $C$, and $\Pi_{J,\chi}$ the projector onto the joint eigenspace of a signed isotropic group $(J,\chi)$. Then:

(a) (Born-weighted RB)
$$|T|\ \ge\ \chi(\Psi)+\sum_{t\in T}\Big(1-\mathbb E_S\big\|\Pi_{S\cap L_t,\ \chi_t|_{S\cap L_t}}\,\hat\phi\big\|^2\Big).$$

(b) $\Pr_\sigma[\langle\sigma|T\rangle=0]=0$ for the one-qubit $T$, so any statement "$\chi(\phi\otimes\Psi)\ge h(q_\phi)\chi(\Psi)$ for all $\Psi$" with $q_\phi=\Pr_\sigma[\langle\sigma|\phi\rangle\ne0]$ and $h(1)>1$ is false.

(c) For $k\le3$ and every unit $\phi$, $\mathbb E_\sigma|\langle\hat\sigma|\hat\phi\rangle|^{2k}=k!/\prod_{i=0}^{k-1}(2^m+i)$, with $\sigma$ a uniform stabilizer state.

(d) $2^{-m}\sum_P\langle\hat W_m|P|\hat W_m\rangle^4=\frac{7m-6}{m^3}$, the sum over the $4^m$ Hermitian Pauli strings.

## Description

(a) Draw $S$ uniformly, then the sign character $\lambda$ with probability $|\langle\hat\sigma_{S,\lambda}|\hat\phi\rangle|^2$; for fixed $S$ the states $\sigma_{S,\lambda}$ form an orthogonal basis.
- Then $\langle\sigma|\phi\rangle\ne0$ almost surely, so the survivors of $\langle\sigma|_C$ span a space containing $\Psi$, and $N(\sigma)\ge\chi(\Psi)$.
- A term survives iff $\lambda$ agrees with $\chi_t$ on $S\cap L_t$ (S38331(i)). The survivors span that joint eigenspace, which gives the displayed kill rate.
- Equality for stabilizer $\phi$ with product terms; for $T\otimes T$ both rates are $0$.
- RB's loss term $\frac{40}m\chi(\Psi)$ (S38332) is thus an artifact of the uniform measure, and the orthogonality scalar is not needed. The Born distribution is fixed before $T$, so the per-term cap S38334 and the linear barrier S38605(d) still apply.

(b) $T$ beats $W_m$ ($q_{W_m}\ge1-\frac{40}m$) on this scalar, and $\chi(T\otimes T)=\chi(T)$.

(c) The projective 3-design property of stabilizer states (literature: Kueng–Gross, Webb, Zhu; not re-derived). So second and third moments of $\langle\sigma|W_m\rangle$ say nothing about $W_m$.

(d) $Z$-strings contribute $\frac{3m-2}{m^3}$, via $\mathbb E(\sum\epsilon_i)^4=3m^2-2m$. Strings with $X$-part of weight 2 contribute $\frac{4(m-1)}{m^3}$. The quantity is multiplicative under $\otimes$ and equals $\frac34$ for $T$, so it is a pinned scalar (S39063). Its relation to fourth moments is from the literature (Gross–Nezami–Walter), not re-derived.

## Evidence

`attacks/round59-bk-star/12-large-m-scalars.md` §1.3.

## History

- 2026-11-23 created in round 59 (wave 2, line 12).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/15-referee-12.md (fixes listed there).
