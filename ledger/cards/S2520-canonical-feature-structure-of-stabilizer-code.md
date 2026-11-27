---
id: S2520
aliases: [S2520]
kind: lemma
title: canonical feature structure of a stabilizer code - shared quadratic form and master flat
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1421]
assumes: []
concludes: []
related: [S1425, S1481, S1483, S1700, S2521, S3813]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: []
superseded_by: S3814
tags: [approximate-degree, stabilizer-codes, quadratic-forms, feature-clustering, sinha-lovitz, round31]
lean:
statement_sha: 0d4664b338c7ace3
---

## Statement

Let $\mathcal C\subseteq(\mathbb C^2)^{\otimes n}$ be a stabilizer code of dimension $d=2^\ell$ ($\ell\ge0$), and let $|u_0\rangle\in\mathcal C$ be any normalized stabilizer state in $\mathcal C$, written in the computational basis as $|u_0\rangle(x)=2^{-\dim(A_0)/2}\mathbf 1_{A_0}(x)\tau_0(x)$ with $\tau_0(x)=i^{\ell_0(x)}(-1)^{q_0(x)}$, where $A_0=x_0+V_0\subseteq\mathbb F_2^n$ is an affine flat of codimension $\kappa_0=n-\dim(V_0)$, $\deg_{\mathbb F_2}\ell_0\le1$, and $\deg_{\mathbb F_2}q_0\le2$. Then:
1. $\mathcal C$ admits an orthonormal stabilizer basis $\{|u_y\rangle=P_1^{y_1}\cdots P_\ell^{y_\ell}|u_0\rangle:y\in\mathbb F_2^\ell\}$ for Pauli operators $P_r=i^{c_r}X^{a_r}Z^{b_r}\in\mathcal P_n$ ($1\le r\le\ell$) in which every basis state $|u_y\rangle$ shares the exact same degree-$2$ quadratic phase $(-1)^{q_0(x)}$: for $a(y)=\sum_{r=1}^\ell y_ra_r\in\mathbb F_2^n$, there exist $\zeta_y\in\mu_4$ and an affine-linear form $\ell_y:\mathbb F_2^n\to\{0,1\}$ whose linear part depends $\mathbb F_2$-linearly on $y\in\mathbb F_2^\ell$ such that
$$|u_y\rangle(x)=2^{-\dim(A_0)/2}\zeta_y\,\mathbf 1_{A_0+a(y)}(x)\,i^{\ell_0(x)}(-1)^{q_0(x)\oplus\ell_y(x)}.$$
2. Setting $W_X=\mathrm{span}_{\mathbb F_2}(a_1,\dots,a_\ell)$ and $\ell_X=\dim(W_X/(W_X\cap V_0))\le\min(\ell,\kappa_0)$, all $2^\ell$ support flats $A_0+a(y)$ lie inside the single master affine flat $A_{\mathcal C}:=A_0+W_X$ of codimension $\kappa_{\mathcal C}=\kappa_0-\ell_X$, and there exist $\ell$ affine-linear forms $\lambda_1,\dots,\lambda_\ell:\mathbb F_2^n\to\{0,1\}$ such that every vector $v\in\mathcal C$ has the form
$$v(x)=\mathbf 1_{A_{\mathcal C}}(x)\,\tau_0(x)\,\Psi_v\bigl(\lambda_1(x),\dots,\lambda_\ell(x)\bigr)$$
for a function $\Psi_v:\{0,1\}^\ell\to\mathbb C$.

## Description

Inside any stabilizer code $\mathcal C$ of dimension $d=2^\ell$, the orthonormal stabilizer basis obtained by Pauli translations of a reference state $|u_0\rangle\in\mathcal C$ (as in Lemma 3.1 and Lemma 4.4 of arXiv:2610.06819) does not introduce new quadratic forms or unrelated support flats: because a shift $x\mapsto x\oplus a(y)$ changes a quadratic form $q_0(x)$ over $\mathbb F_2$ only by the bilinear polarization $B_0(x,a(y))$ (which is linear in $x$ and linear in $y$) and changes $\ell_0(x)\bmod4$ only by $(\gamma_0\cdot a(y))(1+2\ell_0(x))\bmod4$, all $2^\ell$ basis states share the single quadratic phase $\tau_0(x)=i^{\ell_0(x)}(-1)^{q_0(x)}$. Their supports are parallel cosets of $V_0$ inside the master flat $A_{\mathcal C}=A_0+W_X$, distinguished by $\ell_X$ defining linear equations of $A_0$ inside $A_{\mathcal C}$, while the remaining $\ell-\ell_X$ dimensions of $\mathcal C$ contribute $\ell-\ell_X$ linear character forms. Consequently, after factoring out $\tau_0(x)$, any vector $v\in\mathcal C$ depends on one master flat indicator $\mathbf 1_{A_{\mathcal C}}(x)$ and at most $\ell=\log_2(\dim\mathcal C)$ linear forms. Feeds the code-cluster approximate-degree bound [[S2521]].

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 2, Lemma 2.1.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R04.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Wrong. Clause 1 holds. Clause 2 fails for fixed $\tau_0$: $C$ the $+1$ space of $-YY$, $q_0=\ell_0=0$; $|01\rangle-|10\rangle$ takes three values, one affine form gives two. Route's span step is false. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: fixed $\tau_0$ with $\ell$ forms false; true after re-extending $q_0$ off $A_0$, S3814, proof in note N2; clause 1 is S3813.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
