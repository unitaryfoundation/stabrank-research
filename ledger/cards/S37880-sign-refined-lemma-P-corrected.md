---
id: S37880
aliases: [S37880]
kind: lemma
title: sign-refined Lemma P (corrected) - if the block projection U of the X-parts of a common sign group G has a vector of weight at least 2, some element of G with two X-ones in B fixes u and a fraction (1/2 - omega)/(1 - omega) of N'; spanning-tree form 25/57
status: refereed
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S36330, S36780, S37381]
assumes: []
concludes: []
related: [S37743, S37742, S35821, S37881]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md, attacks/round57-layer-three/07-referee-03.md]
referees: [attacks/auto-S37880-referee-sign-lemma-p/referees.md#01-referee-s37880]
superseded_by:
tags: [Pauli-projection, closure, structure, third-layer]
lean:
statement_sha: 30f83a27a3414e1c
---

## Statement

Let $u$ be a stabilizer state, $B$ a coordinate set, $N'$ a finite set of stabilizer states, and $G$ a subgroup of the group of Hermitian Pauli operators $Q$ with $Qu=u$, such that $Qw=\pm w$ for all $Q\in G$ and $w\in N'$. Let $U=\pi_B(X(G))\le\mathbb F_2^B$ ($X(Q)$ the $X$-part) and $\omega=|\{v\in U:|v|\le1\}|/|U|$; always $\omega\le(\dim U+1)2^{-\dim U}$. If $\omega<1$, then some $Q\in G$ whose $X$-part has at least two ones in $B$ fixes $u$ and at least $\frac{1/2-\omega}{1-\omega}|N'|$ elements of $N'$; if moreover $Qw=w$ for all $Q\in G$, $w\in N'$, some such $Q$ fixes every element of $N'$. In particular, if $Y\supseteq N\cup\{u\}$ is a finite set of stabilizer states with $\dim\pi_B(V_u)-\mathrm{MST}_\delta(Y)\ge6$ ($\delta$ the Lagrangian distance of S36780), some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $u$ and at least $\frac{25}{57}|N\setminus\{u\}|$ elements of $N$.

## Description

Corrects [[S37743]], whose general clause omitted $\omega<1$ and is false when $\omega=1$ (e.g. $G=\{I\}$: no element has two $X$-ones in $B$). The spanning-tree clause of S37743 (with $\frac{25}{64}$) was correct and is kept here with the sharper constant.

Proof. $Q\mapsto\varepsilon_w(Q)$, $Qw=\varepsilon_w(Q)w$, is a homomorphism on the elementary abelian group $G$, so a uniform $Q\in G$ has $\varepsilon_w(Q)=1$ with probability $1$ or $\frac12$. The $X$-part map is a homomorphism on $G$, so $\pi_BX(Q)$ is uniform on $U$ and the event $E=\{|\pi_BX(Q)|\ge2\}$ has probability $1-\omega>0$. With $Z$ the number of fixed $w\in N'$: $\mathbb E[Z\mathbf 1_E]\ge(\frac12-\omega)|N'|$, so $\mathbb E[Z\mid E]\ge\frac{1/2-\omega}{1-\omega}|N'|$. The weight-$\le1$ vectors of $U$ are $0$ and independent unit vectors, at most $\dim U+1$. Spanning-tree form: $G$ = preimage in $\mathrm{Stab}(u)$ of $L_u\cap\bigcap_YL_y$, of codimension $\le\mathrm{MST}_\delta(Y)$ ([[S37381]]); its elements have classes in every $L_w$, so $Qw=\pm w$ ([[S36330]] Lemma A(a)); $X(\mathrm{Stab}(u))=V_u$ gives $\dim U\ge6$, $\omega\le\frac7{64}$, and $\frac{25/64}{57/64}=\frac{25}{57}$.

Meaning: the R5 move ([[S35821]]) needs many fixed terms, not all; a block Pauli fixes a constant fraction of any cluster of spanning-tree cost $\le\pi-6$, however large. It certifies, it does not force: nothing known produces clusters of $\gg\pi$ terms with tree cost $\le\pi$ in optimal decompositions of $W$-products.

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.3 (original proof); `attacks/round57-layer-three/07-referee-03.md` §1.1 (re-derivation, the $\omega=1$ defect, the constant $\frac{25}{57}$).

## History

- 2026-11-23 created in round 57 by referee 07 (of line 03), superseding S37743 (missing hypothesis $\omega<1$).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-12-02 agent B (pull request 60): fresh-context referee (`attacks/auto-S37880-referee-sign-lemma-p/referees.md#01-referee-s37880`), given the Statement, both proof files and the cards used: Correct. Each clause re-derived: $\omega\le(\dim U+1)2^{-\dim U}$ since the unit vectors of $U$ are independent; each sign character on $G$ fixes $w$ on all of $G$ or on exactly half; averaging over $Q$ with $\pi_BX(Q)$ uniform on $U$ gives the fraction; in the spanning-tree clause the sign group has codimension at most $\mathrm{MST}_\delta(Y)$ (from the proof of [[S37381]]) and $X(\mathrm{Stab}(u))=V_u$, so $\dim U\ge6$, $\omega\le7/64$ and the fraction is $25/57$ of $|N\setminus\{u\}|$. Notes: $N$ is not declared in the last clause (any finite set of stabilizer states with $N\cup\{u\}\subseteq Y$ works, applied with $N'=N\setminus\{u\}$); the codimension bound is in the proof, not the Statement, of S37381. A worked example ($u=|+\rangle^{\otimes6}$, $N'=\{Z_ju\}$) is nearly tight. Status set to refereed.
