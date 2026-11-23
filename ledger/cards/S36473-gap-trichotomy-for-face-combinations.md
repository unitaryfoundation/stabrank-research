---
id: S36473
aliases: [S36473]
kind: theorem
title: gap trichotomy for G1 - at a locally maximal term, for every k either one block-directed Pauli fixes k+1 terms, or the term is padded by fewer than k aligned cleaners, or a constant is cancelled on a flat by pieces of invariance codimension at least (p-1)/3^k; aligned combinations give rate (1/2) log_3(p / log K)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36091, S35820, S35821, S34250]
assumes: []
concludes: []
related: [S36371, S36372, S36331, S36330, S36093, S36474, S36475, S36477]
proofs: [attacks/round55-beyond-linear/01-unbounded-rate.md]
referees: [attacks/round55-beyond-linear/06-referee-01.md]
superseded_by:
tags: [W-state, product, alignment, multi-face, G1, move, rate, second-layer]
lean:
statement_sha: 11e7d30855b90f1c
---

## Statement

Let $T$ be a finite set of pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ such that $\sum_Tc_uu$ vanishes at every point with at least two ones in a coordinate set $B$. Let $t\in T$, $d=\dim A_t$, $p=\dim\pi_B(A_t)\ge6$, $I_B\subseteq B$ a set of $p$ coordinates affinely independent on $A_t$, $Y=A_t\cap\{|x_{I_B}|\ge2\}$, $R=\{u\ne t:A_u\cap Y\ne\emptyset\}$, and assume $\dim A_u\le d$ for $u\in R$. For $u\in R$ let $F_u=A_t\cap A_u$, $\psi_u=u/t$ on $F_u$, $g_u=\psi_u\mathbf 1_{F_u}$, $I_u=\{v:\psi_u(x+v)=\psi_u(x)\ \forall x\in F_u\}$, $\sigma_u=d-\dim I_u$; order $R=\{u_1,\dots,u_N\}$ with $\sigma_{u_1}\le\dots\le\sigma_{u_N}$ and put $\Sigma_r=\sum_{j\le r}\sigma_{u_j}$. For every integer $k\ge1$, with $G_k=\lfloor(p-1)/3^k\rfloor$, one of the following holds: (A) some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t,u_1,\dots,u_k$; (B) for some $2\le r\le k-1$, $c_tt+\sum_{j\le r}c_{u_j}u_j$ vanishes on $A_t$ and some Hermitian Pauli whose $X$-part has two ones in $B$ fixes $t,u_1,\dots,u_r$; (C) for some $0\le r\le k-1$ with $2\Sigma_r\le p-2$ there are a coset $C$ of $\bigcap_{j\le r}I_{u_j}$ in $A_t$ and $\lambda\ne0$ with $\dim C\ge d-\Sigma_r$, $\dim\pi_{I_B}(C)\ge p/2+1$, $|C\cap Y|\ge|C|/2$, $\lambda+\sum_{j>r}c_{u_j}g_{u_j}=0$ on $C\cap Y$, and $\dim\{v:\psi_{u_j}(x+v)=\psi_{u_j}(x)\ \forall x\in F_{u_j}\cap C\}\le\dim C-G_k$ for every $j>r$ with $F_{u_j}\cap C\ne\emptyset$. If moreover $\dim F_u-\dim I_u\le\delta_0$ for all $u\in R$, then (C) implies $N\ge2^{G_k-\delta_0-1}$.

## Description

G1 (pair-faces of a top term cancelled by combinations) in full generality, at one term. Proof: aligned prefixes ($2\Sigma_r\le p-2$) share a block-directed Pauli by the cokernel bound S36091 with $e_u\le\sigma_u$; the partial sums $f_r=c_t+\sum_{j\le r}c_{u_j}g_{u_j}$ are invariant under $\bigcap_{j\le r}I_{u_j}$; a gap $\sigma_{r+1}\ge2\Sigma_r+G_k$ exists below the first $r$ with $2\Sigma_r\ge p-1$ (else $\Sigma$ grows at most by a factor 3 per step); at the gap either $f_r\equiv0$ on $A_t$ (padding) or $f_r$ is a nonzero constant on a coset where the face identity leaves only weakly aligned pieces (restriction raises invariance by at most the codimension, S35820). Corollary (bounded deficiency): with $k=\lfloor\log_3\frac{p-1}{\log_2|T|+\delta_0+2}\rfloor$, (C) is impossible, so a decomposition of $W_a\otimes W_b$ has a move of rate $\frac{k+1}2$ (S35821) or a padding: aligned combinations, near or far, never block unbounded rate except by padding. Extends S36371 (rate 3/2) and S36331 (near pieces). The layer-1 giant web lands in (A) with $k\approx\sqrt p$. Residual: S36474 (padding), S36475 (UC).

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Sections 1.4 (Theorem 4), 1.5 (Corollary 5), 1.7 (tests).

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/06-referee-01.md (fixes listed there).
