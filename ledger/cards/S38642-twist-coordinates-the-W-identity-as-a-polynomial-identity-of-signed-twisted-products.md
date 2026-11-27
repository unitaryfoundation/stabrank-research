---
id: S38642
aliases: [S38642]
kind: lemma
title: Twist coordinates - relative to a unit e_i the slices of a term over the odd hull are signed products of commuting twisted Paulis applied to one slice, and the full W identity is sum_t G_t(z) = (1 + sum_l z_l) Psi
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38330, S38251, S38331, S38253]
proofs: [attacks/round59-bk-star/02-entangled-regime.md]
referees: [attacks/round59-bk-star/08-referee-02.md]
superseded_by:
tags: [W-tower, normal-form, twist, vanishing, coordinates]
lean:
statement_sha: 355451d665e1eae1
---

## Statement

Let $t$ be a stabilizer state on $C\cup R$ supported on odd-weight strings of $C$, $S_t=\{i:e_i\in\pi_C(\mathrm{supp}\,t)\}$, $i\in S_t$, $L_0\subseteq S_t\setminus\{i\}$, and for $L\subseteq C\setminus\{i\}$ let $x(L)=e_i+\sum_{l\in L}(e_i+e_l)$. There are commuting Hermitian Paulis $Q_l$ ($l\in L_0$) on $R$, $\lambda_l\in\mathbb Z_4$ and $b_{ll'}\in\mathbb F_2$ such that $\langle x(L)|_Ct=(-1)^{\sum_{\{l,l'\}\subseteq L}b_{ll'}}\prod_{l\in L}(i^{\lambda_l}Q_l)\,\langle e_i|_Ct$ for all $L\subseteq L_0$. Consequently, if $W_m\otimes\Psi=\sum_tc_tt$ with every $t$ supported on odd strings and $S_t=C$ for all $t$, then with $s_t=c_t\langle e_i|_Ct$ and the data $(Q^t_l,\lambda^t_l,b^t)$ of each term,
$$\sum_t\sum_{L\subseteq C\setminus\{i\}}z^L(-1)^{\sum_{\{l,l'\}\subseteq L}b^t_{ll'}}\prod_{l\in L}(i^{\lambda^t_l}Q^t_l)\,s_t=\Big(1+\sum_{l\ne i}z_l\Big)\Psi$$
as multilinear polynomials in the variables $z_l$.

## Description

Proof from the normal form S38330, $t=\kappa\sum_{x\in P}i^{a(x)}|x\rangle U|\tau(x)\rangle$: $\tau$ affine gives $U|\tau(x(L))\rangle=\prod_{L}Q_l\,U|\tau(e_i)\rangle$ with $Q_l=\pm UX^{\tau(e_l)+\tau(e_i)}U^\dagger$; the $\mathbb Z_4$-quadratic in affine coordinates is $a_0+\sum\lambda_ly_l+2\sum b_{ll'}y_ly_{l'}$; $x(L)$ runs over all odd strings, and $W_m(x(L))=1$ iff $|L|\le1$. Degree $0,1$ are the slice identities, degree $\ge2$ the vanishing (weight of $x(L)$ is $|L|$ or $|L|+1$). Incomplete terms ($S_t\ne C$) add error terms supported on terms with $\{i\}\cup L\not\subseteq S_t$ (route file, Corollary 3). Product bras $\bar\phi_\zeta(x(L))=\prod_{l\in L}\zeta_l$, $\zeta_l\in\{0,\pm1,\pm i\}$, are admissible, map $W_m\otimes\Psi$ to $(1+\sum\zeta_l)\Psi$, and act on a sign-free complete term as a product of commuting Pauli projectors and Cliffords; they kill it only through its dependency code $\{L':\prod_{L'}Q_l\in\langle i\rangle\mathrm{Stab}(s_t)\}$, which is $0$ for fully twisted terms. For a magic block the target is the product $\prod_l(1+\omega z_l)$; for $W$ it is affine-linear with all coefficients of degree $\ge2$ zero.

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §1.3 (Lemma 3, Corollary 3).

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
