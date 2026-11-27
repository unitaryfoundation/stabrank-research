---
id: S40644
aliases: [S40644]
kind: lemma
title: Quadratic-phase Pauli average lemma - E_{g in K}[(-1)^Q(g) g] = 2^(-r) U Pi_M with dim M = 2^(2r) D and unconditional extent bound sqrt(D) ||v||
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2301, S4271]
assumes: []
concludes: []
related: [S3505, S40645]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [pauli-average, quadratic-form, Clifford, extent, NORM-BASED, round62]
lean:
statement_sha: ef350270f7c0e3a4
---

## Statement

Let $K$ be an abelian group of Hermitian signed Paulis on $n$ qubits with $-I\notin K$, $|K|=2^k$, stabilizing the code $\mathcal C(K)$ of dimension $D=2^{n-k}$. Let $Q:K\to\mathbb F_2$ be a quadratic form on $K\cong\mathbb F_2^k$ whose alternating polar form $B_Q(g,g')=Q(gg')+Q(g)+Q(g')+Q(I)$ has rank $2r$ ($0\le2r\le k$), and set $T:=\mathbb E_{g\in K}[(-1)^{Q(g)}g]$. Then:

1. $T=2^{-r}U\Pi_{\mathcal M}$, where $U\in\mathrm{Cliff}_n$ commutes with the orthogonal projector $\Pi_{\mathcal M}$ onto a stabilizer code $\mathcal M$ of dimension $\dim\mathcal M=2^{2r}D$.
2. Consequently, $\|T\|_{\mathrm{op}}=2^{-r}$, $\chi(Tv)\le\chi(v)$ for every $v\in(\mathbb C^2)^{\otimes n}$, and $\Lambda_S(Tv)\le\sqrt D\,\|\Pi_{\mathcal M}v\|\le\sqrt D\,\|v\|$ unconditionally in $r$.
3. If in addition $\mathcal C(K)$ contains a full-support phase $\phi_0$, then $\mathrm{range}(T)$ has an orthonormal basis of $2^{2r}D$ full-support phases, and $\Lambda_{\mathrm{fs}}(Tv)\le\sqrt D\,\|v\|$ unconditionally in $r$.
4. More generally, if $\pi:V\to K$ is a surjective homomorphism from a finite elementary abelian $2$-group $V$ onto $K$ with kernel $N$, and $Q:V\to\mathbb F_2$ is a quadratic form of polar rank $2r$ satisfying $B_Q(V,N)=0$, then $\widetilde T:=\mathbb E_{x\in V}[(-1)^{Q(x)}\pi(x)]$ equals $0$ when $Q|_N$ is nonconstant and reduces to (1)-(3) on $K\cong V/N$ when $Q|_N$ is constant; in all cases $\|\widetilde T\|_{\mathrm{op}}\le2^{-r}$ and $\Lambda_S(\widetilde Tv)\le\sqrt D\,\|v\|$ (and $\Lambda_{\mathrm{fs}}(\widetilde Tv)\le\sqrt D\,\|v\|$ in the full-support case).

## Description

NORM-BASED. Structural engine behind the exact 3-cluster symplectic elimination identity [[S40645]]. When a Pauli average over an abelian stabilizer group $K$ is weighted by a quadratic character $(-1)^{Q(g)}$ (arising from symplectic sign mismatches), the $2^r$ growth of the code dimension $\dim\mathcal M=2^{2r}D$ cancels the $2^{-r}$ singular value identically, giving an $r$-independent extent bound $\Lambda_S(Tv)\le\sqrt D\,\|v\|$ alongside the exponentially decaying operator norm $\|T\|_{\mathrm{op}}=2^{-r}$.

Proof idea: conjugate $K$ by $C\in\mathrm{Cliff}_n$ to $\{Z^a\otimes I_{n-k}:a\in\mathbb F_2^k\}$; then $CTC^\dagger$ is diagonal with entries $\widehat{(-1)^Q}(z)$, which by Dickson's normal form equals $\pm2^{-r}$ times a real quadratic phase supported on an affine flat of dimension $2r$ in $\mathbb F_2^k$, hence $2^{-r}$ times a diagonal Clifford times a code projector of rank $2^{2r}D$. In the full-support case, conjugating by $\mathrm{diag}(\phi_0)$ turns $K$ into a pure-$X$ group whose Walsh eigenbasis $\{D_0H^{\otimes n}|w\rangle\}$ diagonalizes $T$ directly in full-support phases.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.5 (Lemma 5).

## History

- 2026-11-25 created in round 62 by line 07.
