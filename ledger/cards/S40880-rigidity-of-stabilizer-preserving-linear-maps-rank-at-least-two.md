---
id: S40880
aliases: [S40880]
kind: theorem
title: Rigidity of stabilizer-preserving linear maps - every map of rank at least 2 sending Stab_n into C Stab_m is c W Pi_K for a stabilizer code K and Clifford isometry W
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001]
assumes: []
concludes: []
related: [S40644, S40761, S40881, S40882]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: [attacks/round62-dicke-beyond-32-25/16-referee-13.md]
superseded_by:
tags: [stabilizer-preserving, clifford, stabilizer-code, rigidity, structure, round62]
lean:
statement_sha: fa96f93186e0eaff
---

## Statement

Let $M:(\mathbb C^2)^{\otimes n}\to(\mathbb C^2)^{\otimes m}$ ($n,m\ge1$) be a linear operator such that $M(|s\rangle)\in\mathbb C\cdot\mathrm{Stab}_m$ for every $|s\rangle\in\mathrm{Stab}_n$ (i.e., $M$ sends every $n$-qubit stabilizer state to $0$ or a scalar multiple of an $m$-qubit stabilizer state). Then either:

1. $\mathrm{rank}(M)\le1$, in which case $M=|\alpha\rangle\langle\beta|$ for some $|\alpha\rangle\in\mathrm{Stab}_m$ and arbitrary $|\beta\rangle\in(\mathbb C^2)^{\otimes n}$; or
2. $\mathrm{rank}(M)=2^k\ge2$ for an integer $1\le k\le\min(n,m)$, and $M=c\,W\Pi_{\mathcal K}$, where $c>0$, $\mathcal K\subseteq(\mathbb C^2)^{\otimes n}$ is a stabilizer code of dimension $2^k$, and $W:\mathcal K\to(\mathbb C^2)^{\otimes m}$ is a Clifford isometry mapping $\mathcal K$ onto a stabilizer code $\mathcal C'\subseteq(\mathbb C^2)^{\otimes m}$ of dimension $2^k$ (when $m=n$, $W$ extends to a Clifford unitary $U\in\mathrm{Cliff}_n$ so $M=c\,U\Pi_{\mathcal K}$).

## Description

Elementary complete classification of stabilizer-preserving linear operators. Rules out any "exotic non-code" stabilizer-preserving operator of rank $\ge2$: every linear map preserving the set of stabilizer rays (with $\mathrm{rank}\ge2$) is automatically a scalar multiple of a Clifford isometry restricted to a stabilizer code $\mathcal K$. Together with [[S40881]], this closes the non-code elimination loophole left outside [[S40761]](b).

Proof idea: (1) Square-circle lemma on the 6 stabilizer states in $\mathrm{span}(|x\rangle,|y\rangle)$ whenever $M|x\rangle,M|y\rangle$ are linearly independent forces $M|x\rangle\perp M|y\rangle$, $\|M|x\rangle\|=\|M|y\rangle\|$, and after one $C\in\mathrm{Cliff}_m$ makes $CM|x\rangle=c_0\theta(x)|z_k\rangle$ on ray-classes $S_1,\dots,S_q$ with $\theta(x)\in\mu_4$. (2) Testing 2-flats, 3-flats, and 4-flats with Parseval + the parallelogram law proves each $S_k$ is an affine subspace of $\mathbb F_2^n$ on which $\theta|_{S_k}$ is a $\mathbb Z_4$-quadratic phase. (3) Testing $(d_i+1)$-flats across two classes forces equal sizes $|S_i|=2^d$, parallel cosets $S_j=S_i\oplus a$, affine image $z:S/U\hookrightarrow\mathbb F_2^m$ ($q=2^k$), and global $\mathbb Z_4$-quadraticity of $\theta$ on the $(d+k)$-flat $S$, yielding $M=cW\Pi_{\mathcal K}$ explicitly.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.1 (Theorem 1).

## History

- 2026-11-25 created in round 62 by line 13.
