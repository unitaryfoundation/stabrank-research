---
id: S38331
aliases: [S38331]
kind: lemma
title: random stabilizer bras - a uniform stabilizer bra on C kills a stabilizer state t on C u R with probability p_t = E[1 - 2^(-dim(S cap L_t))], between 2^(-r)/12 and 2^(-r) (at least 1/6 for products), and is orthogonal to W_m with probability at most 40/m
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38330, S38332, S38334]
proofs: [attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md]
referees: [attacks/round58-tower-growth/08-referee-03.md]
superseded_by:
tags: [stabilizer-state, random, Lagrangian, entanglement, W-state, kill]
lean:
statement_sha: d2c4976b002c051c
---

## Statement

Let $C$, $R$ be disjoint qubit sets, $|C|=m\ge1$, and $\sigma$ a uniformly random stabilizer state on $C$ (uniform over rays), with unsigned stabilizer group $S_\sigma$. For a stabilizer state $t$ on $C\cup R$ let $L_t$ be the set of Paulis $g$ on $C$ with $\pm g\otimes I_R$ in the stabilizer group of $t$ (isotropic, $\dim L_t=m-r_t$, $2^{r_t}$ the Schmidt rank across $C|R$), and $p_t=\Pr_\sigma[\langle\sigma|_Ct=0]$. Then (i) $p_t=\mathbb E_\sigma\big[1-2^{-\dim(S_\sigma\cap L_t)}\big]$; (ii) $p_t=0$ if $r_t=m$, $\frac1{12}2^{-r_t}\le p_t\le2^{-r_t}$ if $1\le r_t\le m-1$, and $\frac16\le p_t<0.59$ if $r_t=0$; (iii) $\Pr_\sigma[\langle\sigma|W_m\rangle=0]\le40/m$.

## Description

(i) $\|\langle\sigma|_Ct\|^2=2^{-m}\sum_{g\in S_\sigma\cap L_t}\chi_\sigma(g)\chi_t(g)$, a character sum, zero iff the signs disagree somewhere on $S_\sigma\cap L_t$; a uniform stabilizer state is a uniform Lagrangian with an independent uniform sign character. (ii) Union bound and Bonferroni with $\Pr[v\in S]=\frac1{2^m+1}$ and $\Pr[U\subseteq S]=\frac1{(2^{m-1}+1)(2^m+1)}$ for an isotropic plane $U$; for products, $\Pr[0\notin\mathrm{supp}\,\sigma]=1-\mathbb E[2^{-\mathrm{codim}}]$ and $\Pr[\text{full support}]=\prod_{i\le m}\frac{2^i}{2^i+1}\in(0.41,\frac23]$. (iii) Given its dimension the support is a uniform flat; given the support, the values at the (affinely independent) unit vectors in it are i.i.d. uniform fourth roots of unity (the phase group contains all affine $\mathbb Z_4$-forms and the 0/1 matrix of the points has an odd maximal minor); two independent $\pm1$ walks give $\Pr[\sum=0\mid s]\le\frac2{\pi s}$; Chebyshev on the number $s$ of unit vectors in the support (mean $m2^{-c}$, variance at most the mean) and $\Pr[\mathrm{codim}=c]\le2.32\cdot2^{-c(c+1)/2}$. The asymptotic value of $p_t$ for products is $\frac13$.

## Evidence

`attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md` §1.2 (Lemma B).

## History

- 2026-11-23 created in round 58 by line 03.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/08-referee-03.md (fixes listed there).
