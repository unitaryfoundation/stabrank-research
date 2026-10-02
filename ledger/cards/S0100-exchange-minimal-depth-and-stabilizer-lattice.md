---
id: S0100
aliases: [S0100]
kind: definition
title: exchange-minimal depth e_min(V,t), e_min(t); integral and stabilizer lattices L_V, L_S(V)
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041]
related: [S0056, S0057]
proofs: []
referees: []
superseded_by:
tags: [definition, exact, 2-adic, exchange]
statement_sha: 51375e866ccef14f
---

## Statement

Let $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$. A stabilizer state is written unnormalised as $s=\tau\mathbf 1_A$ ($A$ an affine flat, $\tau$ a $\mu_4$-valued Clifford phase), so its entries are units of $R$. For a $\mathbb Q(i)$-space $V\subseteq\mathbb Q(i)^{2^n}$ spanned by stabilizer states let $\Sigma(V)$ be the set of stabilizer states in $V$ (one representative per ray), $L_V=V\cap R^{2^n}$ the integral lattice, $L_S(V)=\sum_{s\in\Sigma(V)}Rs$ the stabilizer lattice, and for a stabilizer basis $B\subseteq\Sigma(V)$, $L_B=\sum_{s\in B}Rs$; $B$ is lattice-maximal if $L_B=L_S(V)$. For $t\in V$ with $t=\sum_{s\in B}c_ss$ the depth is $e(B,t)=\max(0,-\min_sv(c_s))$, and
$$e^{\min}(V,t)=\min_Be(B,t),\qquad e^{\min}(t)=\min\{e^{\min}(V,t):\ t\in V,\ \dim V=\chi(t),\ V\ \text{stabilizer-spanned}\}.$$
$L_V/L_S(V)\cong\bigoplus_iR/\varpi^{a_i(V)}$ defines the elementary divisors; $a_{\max}(V)$ is the largest and $\ell(V)=\sum_ia_i(V)$.

## Description

The basis-free version of the 2-adic depth of [[S0041]]: the deep chain [[S0055]] shows that the depth of one basis is meaningless, so round 25 measures depth after exchanging the basis inside a fixed span ($e^{\min}(V,t)$) and over all rank-attaining spans ($e^{\min}(t)$). Conj 10.7a ([[S0056]]) is to be read for $e^{\min}$.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` §1, Def 1.0 and Def 2.0.

## History

- 2026-10-02 created in round 25 by agent 01.
