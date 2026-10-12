---
id: S0562
aliases: [S0562]
kind: definition
title: sign chains - multiplicity-3 families with virtual protrusions, presented depth 2(L+1)
status: stated
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0001, S0100]
related: [S0387, S0147, S0055, S0560, S0561, S0388]
proofs: []
referees: []
superseded_by:
tags: [definition, chain, multiplicity, 2-adic]
statement_sha: 15ed5aa7192dc57d
---

## Statement

A *sign chain* with levels $k=0,\dots,L$ on $\mathbb F_2^m\times\mathbb F_2^r$ (level $k$ encoded in the last $r$ coordinates) consists of: sets $G_k\subseteq\mathbb F_2^m$ with signs $\epsilon_k:G_k\to\{\pm1\}$, $G_0=\mathbb F_2^m$, $\epsilon_0\equiv1$; partitions $G_k=\bigsqcup_aT^k_a$ into flats with quadratics $q^k_a$ and pieces $u'^k_a=(-1)^{q^k_a}\mathbf 1_{T^k_a\times k}$ (at $k=0$ also $u^0_a=\mathbf 1_{T^0_a\times0}$); $Z_k=\{x\in G_k:\epsilon_k(x)=(-1)^{q^k_a(x)}\}$; for $k<L$ partitions $Z_k=\bigsqcup_jF^k_j$ into flats on which $\epsilon_k$ is constant, pairwise disjoint translates $F^k_j+c_j$, signs $e_j$, pieces $B^k_j=\epsilon_k(F^k_j)\mathbf 1_{F^k_j\times k}+e_j\mathbf 1_{(F^k_j+c_j)\times(k+1)}$, and $G_{k+1}=\bigsqcup_j(F^k_j+c_j)$ with $\epsilon_{k+1}=e_j$ on $F^k_j+c_j$. The family has multiplicity $\le3$. With coefficients $c_k=(-1)^k2^{k-L-1}$ on the level-$k$ pieces and on $B^{k-1}_j$, the sum is $t=\pm\epsilon_L\mathbf 1_{Z_L\times L}$ (integral), of presented depth $2(L+1)$, with $M=2|T^0|+\sum_{k<L}|F^k|+\sum_{k\ge1}|T^k|$ pieces; $w_k=\epsilon_{k+1}\mathbf 1_{G_{k+1}\times(k+1)}=\sum_jB^k_j-\epsilon_k\mathbf 1_{Z_k\times k}\in V$ is the *virtual protrusion* of level $k$.

## Description

The telescoping identity $c_k(w_{k-1}+\sum_au'^k_a)=2c_k\epsilon_k\mathbf 1_{Z_k}$ makes every level double the coefficient. Prop 4.4 of round 26 route 02 ([[S0387]]) is the special case in which each $w_k$ is a single stabilizer state (then $w_k\in\Sigma(V)$ and the lattice depth collapses to $2$); here $w_k$ is a signed union of flats and in general not a stabilizer state, which is why $L_S(V)$ need not catch up ([[S0560]], [[S0561]]). The halving chain [[S0055]] is a different mechanism (coherent, atom count equal to piece count, never lattice-deep). Constructor and exact evaluation: `scripts/r28_02_chain.py`.

## Evidence

`attacks/round28-amax/02-bounds.md` Definition 2.3 and Section 2.3.

## History

- 2026-10-06 created in round 28 by route 02.
- 2026-10-10 round 29: the round-28 "catch-up" is explained ([[S0660]]: level $0$ resets under an $\epsilon$-matching $q_0$, and $\mathbb F_2^5$ has room for only three halvings); two-strand chains keep the full presented depth $2(L+1)$ ([[S0662]], [[S0663]], refereed), so sign chains give $A(M)\ge M/2-1$ ([[S0664]]) and refute [[S0426]], [[S0132]], [[S0156]], [[S0157]], [[S0388]]. Route 02's half-flip and random chains reach $a_{\max}=16$ at $M=34$ (`attacks/round29-depth/02-sign-chains.md`).
