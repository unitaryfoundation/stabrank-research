---
id: S37743
aliases: [S37743]
kind: lemma
title: sign-refined Lemma P - a random element of a common sign-stabilizer group fixes half the terms, so a block Pauli fixes 25/64 of any cluster with pi - MST >= 6, with no cap pi on the cluster size
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S36330, S37381]
assumes: []
concludes: []
related: [S37742, S35821, S37746]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md]
referees: []
superseded_by: S37880
tags: [Pauli-projection, closure, structure, third-layer]
lean:
statement_sha: 67bdfb59a038508e
---

## Statement

Let $u$ be a stabilizer state, $B$ a coordinate set, $N'$ a finite set of stabilizer states and $G\le\mathrm{Stab}(u)$ a subgroup of Hermitian Paulis with $Qw=\pm w$ for all $Q\in G$, $w\in N'$. Let $U=\pi_B(X(G))$ and $\omega=|\{v\in U:|v|\le1\}|/|U|$ (always $\omega\le(\dim U+1)2^{-\dim U}$). Then some $Q\in G$ whose $X$-part has at least two ones in $B$ fixes $u$ and at least $(\frac12-\omega)|N'|$ elements of $N'$; if all signs are $+1$ and $\omega<1$, some such $Q$ fixes all of $N'$. In particular, if $Y\supseteq N\cup\{u\}$ is finite and $\pi^B_u-\mathrm{MST}_\delta(Y)\ge6$, a Hermitian Pauli whose $X$-part has at least two ones in $B$ fixes $u$ and at least $\frac{25}{64}|N\setminus\{u\}|$ elements of $N$.

## Description

$Q\mapsto\varepsilon_w(Q)$ is a character of $G$, so a uniform $Q$ fixes each $w$ with probability $\ge\frac12$, while $\pi_BX(Q)$ is uniform on $U$. The spanning-tree form takes $G$ = the preimage of $\bigcap_YL_y$ in $\mathrm{Stab}(u)$ from the proof of [[S37381]]. Lemma P pays $|N\setminus\{u\}|$ to fix *all* of $N$ (and that can be forced: $w_j=Z_ju$, $u$ full-dimensional, costs $|J|$); the R5 move ([[S35821]]) only needs many, and a fraction costs nothing. Examples: Lagrangian classes (sign variants, distance $0$) of any size; shared factors $\alpha\otimes\beta'$ with $G=\mathrm{Stab}(\alpha)\otimes I$ (trivial signs). So the brief's ceiling (ii) is not a property of Paulis; what is missing is a forcing argument for clusters of $\gg\pi$ terms with spanning-tree cost $\le\pi$ (S37742, S37746).

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.3 (Lemma P$^\pm$, Corollary P$^\pm$1, examples, Proposition D).

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37880 (referee).
