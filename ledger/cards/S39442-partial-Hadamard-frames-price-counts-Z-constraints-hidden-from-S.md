---
id: S39442
aliases: [S39442]
kind: theorem
title: partial-Hadamard frames - under H_S D_B with B uniform symmetric, E 2^codim = 2^(e+1) - 2^(c-|S|) and E Q(codim) <= 2 Q(e), e = Z-constraints of the term avoiding S; budget loss at most |S|
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2303, S2306, S2321, S4483]
assumes: []
concludes: []
related: [S2320, S2322, S39060, S39440]
proofs: [attacks/round60-skeleton-uncertainty/02-full-support-reduction.md]
referees: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
superseded_by:
tags: [full-support, frame, Hadamard, diagonal-Clifford, Sinha-Lovitz, round60]
lean:
statement_sha: afaf78f40fedc3d0
---

## Statement

For a stabilizer state $t$ on $n$ qubits let $Z_t=\{w\in\mathbb F_2^n:\pm Z^w\in G_t\}$, $c(t)=\dim Z_t$ (the codimension of its support), and for $S\subseteq[n]$ let $e_t(S)=\dim(Z_t\cap\mathbb F_2^{[n]\setminus S})$. Let $D_B$ be the diagonal Clifford of a uniformly random symmetric $B\in\mathbb F_2^{n\times n}$ and $H_S$ the Hadamards on $S$. Then:
(a) $c(H_SD_Bt)\ge e_t(S)$ for every $B$, $\mathbb E_B\,2^{c(H_SD_Bt)}=2^{e_t(S)+1}-2^{c(t)-|S|}$, and $\mathbb E_B\,Q(c(H_SD_Bt))\le2\,Q(e_t(S))$, $Q$ as in S4483.
(b) For $v=\sum_{t\in T}c_tt$ some $B$ makes $H_SD_Bv$ a combination of fewer than $2\sum_t2^{e_t(S)}$ full-support $\mathbb Z_4$-quadratic phases, and $|\mathrm{supp}\,H_SD_Bv|\le2^{|S|}|\pi_{[n]\setminus S}(\mathrm{supp}\,v)|$.

## Description

Interpolates between the computational frame ($S=\emptyset$: $e_t=c(t)$, S39440) and the random-Hadamard frame of S2322 ($S=[n]$: expectation $<2$). Every Clifford is $M_1H_SM_2$ with $M_i$ Hadamard-free (Bruhat form), and $M_1$ changes neither codimensions nor support sizes, so frames $H_SD_BL$ ($L$ a linear basis permutation) are the general case. The price of a term in a frame is exponential in the constraints the frame cannot see; the budget $n-\log_2|\mathrm{supp}|$ of the target drops by at most $|S|$.

Proof. $D_B$ sends $X^uZ^w$ to $X^uZ^{w+Bu}$ up to phase; after $H_S$ it is $Z$-type iff $u\subseteq S$ and $(w+Bu)_S=0$. For $u=0$: the $2^{e_t(S)}$ elements with $w\cap S=\emptyset$, always (whence $c\ge e$). For $0\ne u\subseteq S$: $Bu$ is uniform (S2321), probability $2^{-|S|}$; elements with $X$-part $u$ form a coset of $Z_t$ for $u\in X_t=Z_t^\perp$, and $\dim(X_t\cap\mathbb F_2^S)=|S|-c+e$. Sum; the number of $Z$-type stabilizers is $2^{\rm codim}$ (S2306(1)). For $Q$: $Q(c')\le Q(e)Q(c'-e)\le Q(e)2^{c'-e}$ (submultiplicativity, $\delta_0^{(a+b)}=\delta_0^{(a)}\otimes\delta_0^{(b)}$) and $\mathbb E2^{c'-e}\le2$. (b) linearity, integrality, and the support of $H_S$ on $\sum_y|y\rangle_{S^c}\otimes v_y$.

For $W_m^{\otimes J}$ with $s_b\ge1$ qubits of block $b$ in $S$, the budget is at least $\sum_b(m-s_b-\log_2(m-s_b+1))$. At $S=[n]$ only the extent survives: S2320(2) and S39060 give $|T|\gtrsim(J\log m)^2/\log(J\log m)$ (NORM-BASED), polylogarithmic. Novelty for $0<|S|<n$ checked only against the summary in round 51 file `23-codimension-ladder.md` §0.

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 3.

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/08-referee-02.md (fixes listed there).
