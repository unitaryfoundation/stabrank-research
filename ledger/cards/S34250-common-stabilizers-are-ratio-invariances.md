---
id: S34250
aliases: [S34250]
kind: proposition
title: common stabilizers are ratio invariances - the X-parts shared by two stabilizer states are the translations fixing their ratio on the common support
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33800, S34106]
assumes: []
concludes: []
related: [S0122, S0312, S34251, S34253, S34254]
proofs: [attacks/round52-first-rungs/52-cancellation-rigidity.md]
referees: [attacks/round52-first-rungs/60-referee-52.md]
superseded_by:
tags: [structure, junk, stabilizer-group, overlap]
lean:
statement_sha: c490791ea649e46e
---

## Statement

Let $s,s'$ be stabilizer states on $n$ qubits with supports $A_s,A_{s'}$ of dimensions $d_s,d_{s'}$, $F=A_s\cap A_{s'}\ne\emptyset$ of dimension $D_F$ and direction space $V_F$, and $\psi=s'/s$ on $F$. Let $\mathrm{Inv}\,\psi=\{v\in V_F:\psi(y+v)=\psi(y)\ \forall y\in F\}$ and $\rho=\dim V_F-\dim\mathrm{Inv}\,\psi$. Then (a) the $X$-parts of the signed Pauli operators stabilizing both $s$ and $s'$ form exactly $\mathrm{Inv}\,\psi$; (b) there are $2^{n-d_s-d_{s'}+D_F}$ common diagonal stabilizers and $2^{n-d_s-d_{s'}+D_F}(2^{D_F-\rho}-1)$ common non-diagonal ones; (c) for normalised states $|\langle s,s'\rangle|$ equals $2^{D_F-(d_s+d_{s'})/2-\rho/2}$ if $\mathrm{Inv}\,\psi$ is the radical of the polar form of $\psi$, and $0$ otherwise.

## Description

The general form of [[S34106]] (the case $\rho=0$, proportional on $F$). The proof of S34106 uses only the identity $\psi(y+v)=\psi(y)$ on $F$, which is (a) for one $v$. (b) counts cosets of the common diagonal group $\{\pm Z^u:u\in(V_s+V_{s'})^\perp\}$. (c): on a flat, a phase function $\kappa i^{L}(-1)^q$ has derivatives $\chi(u)(-1)^{\beta(u,y)}$ with $\beta$ symmetric bilinear; $\chi$ is a $\pm1$ character on the radical, invariances are its kernel, and $|\mathbb E\phi|^2=2^{-\operatorname{codim}\mathrm{rad}}$ or $0$ (route file, Lemma 1.1).

So one invariant, the invariance codimension $\rho\in\{0,\dots,D_F\}$, decides whether two terms share a non-diagonal Pauli ($\rho<D_F$), how many they share, and their overlap. Example: the two terms of the 36-edge tile of [[S0312]] have $F$ the odd half of $\mathbb F_2^7$, ratio $-(-1)^{\binom{|x|}2}$, polar form the dot product on the even code, radical $0$: $\rho=D_F=6$, nothing shared.

## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Section 1.1 (Lemma 1.1, Proposition 1.2).

## History

- 2026-11-22 created in round 52 by line 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/60-referee-52.md (fixes listed there).
