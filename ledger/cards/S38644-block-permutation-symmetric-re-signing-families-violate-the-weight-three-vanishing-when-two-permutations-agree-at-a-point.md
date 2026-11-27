---
id: S38644
aliases: [S38644]
kind: proposition
title: The block-permutation instance of the symmetric re-signing mechanism S38414 satisfies the weight-3 vanishing at e_a+e_b+e_c only if sigma_a^-1+sigma_b^-1+sigma_c^-1 maps no support point to a unit; it fails whenever sigma_a and sigma_b agree at a point
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38414, S38256, S38411, S38251]
proofs: [attacks/round59-bk-star/02-entangled-regime.md]
referees: [attacks/round59-bk-star/08-referee-02.md]
superseded_by:
tags: [W-tower, re-signing, symmetry, vanishing, S38414]
lean:
statement_sha: 3992fac69ab8875d
---

## Statement

Let $\Psi=W_m^{\otimes j}$ on $R$, $A\subseteq R$ one of its blocks, $\sigma_1,\dots,\sigma_m$ permutations of the qubits of $A$ (acting on vectors by permuting tensor factors), and $\Psi=\sum_sd_ss$ with every $s=\sum_{y\in F_A}(-1)^{q_0(y)+\ell_s\cdot y}|y\rangle_A\otimes r_s$, where $F_A$ is $\mathbb F_2^A$ or the odd-weight coset of $\mathbb F_2^A$, $q_0$ is a permutation-invariant $\mathbb F_2$-quadratic common to all $s$, $\ell_s\in\mathbb F_2^A$, and $r_s$ is a vector on $R\setminus A$. Let $C$ be a block of $m$ qubits and $t_s=\sum_{x\in\mathbb F_2^C}|x\rangle_C\otimes Z_A^{\sum_{l:x_l=1}(\ell_s+\sigma_l\ell_s)}s$. Then $\langle e_l|_Ct_s=\sigma_ls$ for every $l$, and for distinct $a,b,c\in C$ and $x=e_a+e_b+e_c$,
$$\sum_sd_s\langle x|_Ct_s=\sum_{y\in F_A}(-1)^{q_0(y)+q_0(My)}|y\rangle_A\otimes(\langle My|_A\otimes I)\Psi,\qquad M=\sigma_a^{-1}+\sigma_b^{-1}+\sigma_c^{-1}\ \text{over }\mathbb F_2 .$$
This vanishes iff $M(F_A)$ contains no unit vector of $A$. If $\sigma_a(q)=\sigma_b(q)$ for some qubit $q$ of $A$, it does not vanish.

## Description

$\sigma s=Z^{\ell_s+\sigma\ell_s}s$ because $q_0$ is invariant; $(\sigma\ell)\cdot y=\ell\cdot\sigma^{-1}y$; three twists multiply to $Z^{\ell_s+\sigma_a\ell_s+\sigma_b\ell_s+\sigma_c\ell_s}$; the $A$-slices of $W_m^{\otimes j}$ are nonzero exactly at units. If $\sigma_a(q)=\sigma_b(q)=p$ then $Me_p=e_{\sigma_c^{-1}p}$. This is the family of S38414 (referee 05 of round 58, §1.5) with $\mu'=1$, $P'_{s,l}=Z_A^{\ell_s+\sigma_l\ell_s}$. Meaning: the second free re-signing mechanism, which makes IR$_m$ (S38256) and IR$'_m$ (S38411) risky, is not free once the weight-3 vanishing of $W_m\otimes\Psi$ is imposed: all pairs $\sigma_a,\sigma_b$ must disagree everywhere (each $\sigma_a^{-1}\sigma_b$ fixed-point free, e.g. a regular permutation group) and every $M_{abc}$ must avoid the units. For cyclic shifts on $\mathbb Z_m$, $M_{012}$ is multiplication by a trinomial associate of $1+y+y^2$, invertible modulo $y^m-1$ iff $3\nmid m$, so the vanishing fails at $(0,1,2)$ for $3\nmid m$. Not claimed: that every termwise-Pauli symmetric family fails the vanishing (that would be TG for such families).

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §1.5 (Proposition 5).

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
