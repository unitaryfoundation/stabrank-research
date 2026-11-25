---
id: S40402
aliases: [S40402]
kind: lemma
title: multi-block sign-refined Lemma P - if pi_u^B - MST_delta(Y) >= J + 6 then a Pauli with two X-ones in some block fixes u and at least 1319/3367 of N minus u
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36330, S36780, S37381, S37880]
assumes: []
concludes: []
related: [S40400, S40401, S40403, S40404, S40409]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: []
superseded_by: S40602
tags: [Pauli-projection, multi-block, sign-free, cluster, spanning-tree]
lean:
statement_sha: 90dfb821837ce62e
---

## Statement

Let $B_1,\dots,B_J$ be pairwise disjoint coordinate sets ($J\ge1$), $B=\bigsqcup_{r=1}^J B_r$, $u$ a stabilizer state, $N'$ a finite set of stabilizer states, and $G\le\mathrm{Stab}(u)$ a subgroup such that $Qw=\pm w$ for all $Q\in G$ and $w\in N'$. Let $U=\pi_B(X(G))\le\mathbb F_2^B$, $d_0=\dim U$, and $\omega_J=|\{v\in U:|v_{B_r}|\le1\ \forall r=1,\dots,J\}|/|U|$. Then $\omega_J\le(3/4)^{d_0-J}$. If $\omega_J<1$, some $Q\in G$ whose $X$-part has at least two ones in some block $B_r$ fixes $u$ and at least $\frac{1/2-\omega_J}{1-\omega_J}|N'|$ elements of $N'$. In particular, if $Y\supseteq N\cup\{u\}$ is finite with $\dim\pi_B(V_u)-\mathrm{MST}_\delta(Y)\ge J+6$, some Hermitian Pauli operator whose $X$-part has at least two ones in some block $B_r$ fixes $u$ and at least $\frac{1319}{3367}|N\setminus\{u\}|>\frac13|N\setminus\{u\}|$ elements of $N$.

## Description

Multi-block generalization of sign-refined Lemma P ([[S37880]]), with no $+|N|$ sign cost and a constant fraction independent of $J$ and $|N|$.

Proof: filter $U=W_1\oplus\cdots\oplus W_J$ by the block-projection kernels $U^{(r)}=\{v\in U:\pi_{B_1\cup\cdots\cup B_r}(v)=0\}$ with $d_r=\dim W_r$ ($\sum d_r=d_0$) and $\pi_{B_r}|_{W_r}$ injective. Sequential counting across $r=1,\dots,J$ gives at most $\prod_{r=1}^J(d_r+1)$ vectors with weight $\le1$ in every block, so $\omega_J\le\prod_{r=1}^J(d_r+1)2^{-d_r}\le\prod_{r=1}^J(3/4)^{d_r-1}=(3/4)^{d_0-J}$ (using $(d+1)2^{-d}\le(3/4)^{d-1}$ for every integer $d\ge0$). Averaging $Q\in G$ uniformly conditioned on the event $\{\exists r:|\pi_{B_r}(X(Q))|\ge2\}$ gives $\frac{1/2-\omega_J}{1-\omega_J}|N'|$. For $d_0\ge J+6$, $\omega_J\le(3/4)^6=729/4096$ yields $\frac{1319}{3367}>\frac13$.

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.3 (Lemma 1.3).

## History

- 2026-11-25 created in round 62 by line 01.
