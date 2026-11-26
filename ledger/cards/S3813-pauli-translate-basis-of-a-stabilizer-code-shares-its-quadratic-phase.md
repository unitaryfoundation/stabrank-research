---
id: S3813
aliases: [S3813]
kind: lemma
title: Pauli-translate orthonormal basis of a stabilizer code shares the quadratic phase of its reference state
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001]
assumes: []
concludes: []
related: [S1421, S2520, S2521, S3814]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: [attacks/round36-referee/referee-N80.md]
superseded_by:
tags: [stabilizer-codes, quadratic-forms, feature-clustering, round35]
lean:
statement_sha: 6a6085d91551cffc
---

## Statement

Let $\mathcal C\subseteq(\mathbb C^2)^{\otimes n}$ be a stabilizer code of dimension $2^\ell$ and $|u_0\rangle\in\mathcal C$ a normalized stabilizer state, $|u_0\rangle(x)=2^{-\dim A_0/2}\mathbf 1_{A_0}(x)\,i^{\ell_0(x)}(-1)^{q_0(x)}$ with $A_0$ an affine flat, $\deg_{\mathbb F_2}\ell_0\le1$, $\deg_{\mathbb F_2}q_0\le2$. Then there are Paulis $P_r=i^{c_r}X^{a_r}Z^{b_r}$ ($1\le r\le\ell$) such that $|u_y\rangle:=P_1^{y_1}\cdots P_\ell^{y_\ell}|u_0\rangle$ ($y\in\mathbb F_2^\ell$) is an orthonormal basis of $\mathcal C$, and with $a(y):=\sum_ry_ra_r$ there are $\zeta_y\in\mu_4$ and linear forms $\ell_y:\mathbb F_2^n\to\mathbb F_2$, with $y\mapsto\ell_y$ being $\mathbb F_2$-linear, such that
$$|u_y\rangle(x)=2^{-\dim A_0/2}\zeta_y\,\mathbf 1_{A_0+a(y)}(x)\,i^{\ell_0(x)}(-1)^{q_0(x)\oplus\ell_y(x)}.$$

## Description

Clause 1 of the refuted [[S2520]], true as sealed; only the last sentence of clause 2 of the root is false, see [[S3814]]. The route's formula gives a linear $\ell_y$, slightly more than the root's "affine-linear with linear part linear in $y$", and the corrected clause needs this.

Proof. As in Lemma 2.1 of the route: extend generators of the stabilizer group of $\mathcal C$ to generators of that of $|u_0\rangle$ and take the dual Paulis (Sinha-Lovitz, Lemma 2.4). In the computational basis $P^y$ acts by $x\mapsto x\oplus a(y)$ with the sign $(-1)^{b(y)\cdot x}$, and with $\ell_0=\gamma_0\cdot x\oplus\epsilon_0$ and the polar form $B_0$ of $q_0$ one gets
$$\ell_y(x)=b(y)\cdot x\oplus(\gamma_0\cdot a(y))(\gamma_0\cdot x)\oplus B_0(x,a(y)),$$
linear in $x$ and in $y$, the constants going into $\zeta_y$.

## Evidence

- `attacks/round31-argon/12-approx-degree-feature-clustering.md`, Section 2, Lemma 2.1(1)-(2) and proof.
- `attacks/round35-repair/referee-R04.md`, S2520: clause 1 Correct.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2520, clause 1.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N80.md`): Minor. Route's translate formula omits the constant $(-1)^{b(y)\cdot a(y)}$ for the order $X^aZ^b$; it goes into $\zeta_y\in\mu_4$. Dual Paulis, $\ell_y$ linear in $x$ and $y$ rechecked. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
