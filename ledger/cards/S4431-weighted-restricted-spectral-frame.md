---
id: S4431
aliases: [S4431]
kind: theorem
title: weighted restricted spectral frame - a stabilizer span captures at most the low coverage, plus H/(N tau), plus the capture of the eigendirections of K below tau
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round38-prove
uses: [S0001, S0004, S0040, S0041]
assumes: []
concludes: []
related: [S0361, S0066, S0046, S4234]
proofs: [attacks/round38-prove/P12-note.md]
referees: [attacks/round38-prove/referee-Q21.md]
superseded_by:
tags: [capture, Dicke, approximate, frame, round38]
lean:
statement_sha: db64b7543de10523
---

## Statement

Let $1\le k\le n$, $\Lambda=\Lambda_k$, $N=\binom nk$, $\sigma$ unimodular on $\Lambda$, $\psi_\sigma=N^{-1/2}\sigma\mathbf 1_\Lambda$. Let $(s_l)_{l\in I}$ be a finite family of unit stabilizer states, $A_l=\mathrm{supp}\,s_l$, $d_l=\dim A_l$, $V=\mathrm{span}\{s_l\}$. For a real $T$ put $L=\{l:d_l\le T\}$, $H=\{l:d_l>T\}$, $U=\bigcup_{l\in L}A_l$, $r_h=\mathbf 1_{U^c}s_h$, $a'_h=|(A_h\cap\Lambda)\setminus U|$, $H_+=\{h\in H:a'_h>0\}$, $R_0=\mathrm{span}\{r_h:h\in H\setminus H_+\}$, and let $P_0$ be the orthogonal projection onto $R_0^\perp$. Take either Form I: $\mathcal H=H$, $f_h=r_h$; or Form II: $\mathcal H=H_+$, $f_h=P_0r_h$. Let $\nu_h>0$ with $\nu_h\ge a_h'^22^{-d_h}$ for $h\in\mathcal H$, $D=\mathrm{diag}(\nu_h)$, $Bc=\sum_{h\in\mathcal H}c_hf_h$, $K=D^{-1/2}B^*BD^{-1/2}$ with orthonormal eigenvectors $u_i$ and eigenvalues $\kappa_i$. For $\tau>0$ let $R_{<\tau}=\mathrm{span}\{BD^{-1/2}u_i:\kappa_i<\tau\}$. Then, with $\mathrm{cap}_\psi(W)=\|P_W\psi\|^2$,
$$\mathrm{cap}_{\psi_\sigma}(V)\le\frac{|\Lambda\cap U|}N+\frac{|\mathcal H|}{N\tau}+\mathrm{cap}_{\psi_\sigma}(R_{<\tau}),$$
$R_{<\tau}=0$ if $K$ has no eigenvalue in $(0,\tau)$, and $|\Lambda\cap U|\le\sum_{l\in L}D_k(d_l)$.

## Description

Theorem 3.1 and Lemma 3.4 of round 24 route 05, which had no card and no referee. This card also gives the sealed text of [[S0066]] a precise $K$: Form I is what S0066 cites, Form II is what the route's Conj 3.7 says.

Proof idea. $V\subseteq L^2(U)\oplus\mathrm{span}\{r_h\}$, so the low pieces cost only coverage and no angle enters. Each $r_h$ has inner product at most $(\nu_h/N)^{1/2}$ with $\psi_\sigma$. On eigendirections with $\kappa\ge\tau$, Cauchy-Schwarz gives capture at most $|\mathcal H|/(N\tau)$. In Form II the states with $a'_h=0$ are orthogonal to $\psi_\sigma$ and are projected out. The count $|A\cap\Lambda_k|\le D_k(\dim A)$ is that the degree-$k$ monomials of the layer points are independent over $\mathbb F_2$ on $A$.

The bound is tight on one line in the layer. It is a statement about every family, with no size hypothesis: the size enters only when one chooses $\tau$. [[S0361]] takes $k=5$, $\tau=n^{-3+2\epsilon}$.

## Evidence

`attacks/round38-prove/P12-note.md`, section S4431. Source: `attacks/round24-k5/05-straighten.md`, Sections 3.1, 3.2, 3.4.

## History

- 2026-10-31 created in round 38 by agent P12, for S0361.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q21.md`): Correct. Split $L^2(U)\oplus R$, Cauchy-Schwarz on $\kappa\ge\tau$, Form II $\psi\perp R_0$, monomial count all rederived; agrees with route 05 Thm 3.1, Lemma 3.4 at $k=5$; equality at $M=1$ verified. |
- 2026-10-31 Created in round 38 for S0361: Theorem 3.1 and Lemma 3.4 of round 24 route 05; see attacks/round38-prove/P12-report.md.
