---
id: S40602
aliases: [S40602]
kind: lemma
title: multi-block sign-refined Lemma P (corrects S40402) - if pi_u^B - MST_delta(Y) >= J + 6 then a Pauli with two X-ones in some block fixes u and at least 1319/3367 of N minus u
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36330, S36780, S37381, S37880]
assumes: []
concludes: []
related: [S40400, S40401, S40402, S40403, S40404, S40604]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md, attacks/round62-dicke-beyond-32-25/06-referee-01.md]
referees: []
superseded_by:
tags: [Pauli-projection, multi-block, sign-free, cluster, spanning-tree]
lean:
statement_sha: 6ca850199efdb038
---

## Statement

Let $B_1,\dots,B_J$ be pairwise disjoint coordinate sets ($J\ge1$), $B=\bigsqcup_{r=1}^J B_r$, $u$ a stabilizer state, $N'$ a finite set of stabilizer states, and $G\le\mathrm{Stab}(u)$ a subgroup such that $Qw=\pm w$ for all $Q\in G$ and $w\in N'$. Let $U=\pi_B(X(G))\le\mathbb F_2^B$, $d_0=\dim U$, and $\omega_J=|\{v\in U:|v_{B_r}|\le1\ \forall r=1,\dots,J\}|/|U|$. Then $\omega_J\le(3/4)^{d_0-J}$. If $\omega_J<1$, some $Q\in G$ whose $X$-part has at least two ones in some block $B_r$ fixes $u$ and at least $\frac{1/2-\omega_J}{1-\omega_J}|N'|$ elements of $N'$. In particular, if $Y\supseteq N\cup\{u\}$ is finite with $\dim\pi_B(V_u)-\mathrm{MST}_\delta(Y)\ge J+6$, some Hermitian Pauli operator whose $X$-part has at least two ones in some block $B_r$ fixes $u$ and at least $\frac{1319}{3367}|N\setminus\{u\}|\ge\frac13|N\setminus\{u\}|$ elements of $N\setminus\{u\}$ (strictly $>\frac13|N\setminus\{u\}|$ whenever $N\setminus\{u\}\ne\emptyset$).

## Description

Corrected replacement for [[S40402]]. Repairs the boundary case $N\subseteq\{u\}$ where $|N\setminus\{u\}|=0$ and the literal strict inequality $\frac{1319}{3367}|N\setminus\{u\}|>\frac13|N\setminus\{u\}|$ in [[S40402]] read $0>0$, and clarifies that the fixed count is among elements of $N\setminus\{u\}$ (in addition to $u$). Proof unchanged from `01-signfree-directional-closure.md` §1.3 (Lemma 1.3).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.3 (Lemma 1.3); referee audit in `attacks/round62-dicke-beyond-32-25/06-referee-01.md`.

## History

- 2026-11-25 created in round 62 by referee 06 as corrected replacement for S40402.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
