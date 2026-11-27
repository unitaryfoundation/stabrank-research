---
id: S38607
aliases: [S38607]
kind: theorem
title: Code-skeleton law - for a stabilizer span V containing W_m tensor Psi and independent v_l in V, dim V >= (1 - 40/m) chi(Psi) + sum_l Pr[sigma orthogonal to the C-marginal space of v_l]; code marginals count p(s) as stabilizer terms do; closed Pauli-partner classes count one third per term
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38820, S38331, S38500, S38334]
assumes: []
concludes: []
related: [S38332, S38606, S38609, S38613, S38252]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [W-tower, kernel, merge, random-bra, skeleton, gain-law]
lean:
statement_sha: c8499e33bba6b5ab
---

## Statement

Let $C$ ($|C|=m\ge1$) and $R$ be disjoint qubit sets, $\Psi\ne0$ a vector on $R$, and $V$ a linear space spanned by stabilizer states on $C\cup R$ with $W_m\otimes\Psi\in V$. For a vector $v$ on $C\cup R$ let $X_v\subseteq\mathcal H_C$ be the span of the vectors $(I\otimes\langle y|_R)v$. Let $\sigma$ be a uniformly random stabilizer state on $C$. Then for all linearly independent $v_1,\dots,v_k\in V$,
$$\dim V\ \ge\ \Big(1-\frac{40}m\Big)\chi(\Psi)+\sum_{l=1}^k\Pr_\sigma\big[\sigma\perp X_{v_l}\big].$$
If $X_v$ is the joint $(+1)$-eigenspace of a group of $m-s$ independent commuting Hermitian Paulis on $C$, then $\Pr_\sigma[\sigma\perp X_v]=p(s)$ with $p(0)=\frac13(1-2^{-m})$, $\frac1{12}2^{-s}\le p(s)\le2^{-s}$ for $1\le s\le m-1$, and $p(m)=0$. Moreover, if $t$ is a stabilizer state on $C\cup R$ with Schmidt rank $2^r\ge2$ across $C|R$, $C$-local group $L_t$, and $\{P_a\}_{a\in A}$ are Paulis on $C$ representing a Lagrangian $A$ of $L_t^\perp/L_t$, then $\mathrm{span}\{(P_a\otimes I)t\}_{a\in A}$ is spanned by $2^r$ orthogonal vectors $u_\lambda\otimes w_\lambda$ with $u_\lambda$ stabilizer states on $C$ and $w_\lambda$ stabilizer states on $R$.

## Description

Proof. S38604(i),(iii) with $U_l=\mathbb Cv_l$, $h=\chi(\Psi)$, $q\ge1-\frac{40}m$ (S38331(iii)); $\langle\sigma|_Cv=0$ iff $\sigma\perp X_v$. For a code of the signed group $(L,\chi)$: $\|\Pi_{L,\chi}\sigma\|^2=2^{-\dim L}\sum_{g\in S_\sigma\cap L}\chi\chi_\sigma(g)$, zero iff $\chi\chi_\sigma$ is nontrivial on $S_\sigma\cap L$, the criterion of S38331(i); by Clifford transitivity and S38334 this is the kill probability of a stabilizer state of entanglement $s$, with the values of S38500 and S38331(ii). Partner classes: lift $A$ to a Lagrangian $\tilde A\supseteq L_t$; the $2^r$ states $u_\lambda$ with signed Lagrangian $(\tilde A,\lambda)$, $\lambda=\chi_t$ on $L_t$, resolve the code projector of $(L_t,\chi_t)$, which fixes $t$; so $t=\sum_\lambda u_\lambda\otimes w_\lambda$ with $w_\lambda\propto\langle u_\lambda|t\ne0$, and $(P_a\otimes I)t=\sum_\lambda\lambda(P_a)u_\lambda\otimes w_\lambda$ with an invertible character table.

Meaning. Theorem RB (S38332) is the case "the $v_l$ are the terms". Any basis of the span may be used, so the law sees merges and dependences that are invisible to kills of the given terms: a closed partner class of $2^r$ terms contributes $\frac13(1-2^{-m})2^r$ (each $u_\lambda\otimes w_\lambda$ is killed with the product probability), although its terms are each killed with probability $\le2^{-r}$ and merge pairwise at rate $\approx2^{-r}$ (S38606). Applied to every block of the tower. In a stall it becomes the skeleton bound S38609(c); its failure at the PG scale is the open SK$_\theta$ (S38613). Tested on $T\otimes T$: the span has no skeleton (its product vectors $T\otimes T$, $ZT\otimes ZT$ have magic factors), consistent with $\chi(T^{\otimes2})=\chi(T)$ (S38608).

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.3.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
