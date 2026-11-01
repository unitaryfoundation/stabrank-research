---
id: S4509
aliases: [S4509]
kind: proposition
title: Walsh decompositions with pairwise rank distance at least 2 log2(2s) have s > 1/(2F(D^n_k)), cubic at k = 3 for every B
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0004, S0040, S0063, S3502, S3505]
assumes: []
concludes: []
related: [S1710, S3796, S0345, S2385]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T12.md]
superseded_by:
tags: [Dicke, walsh-hadamard, full-support, gram, subclass, round39]
lean:
statement_sha: 4557f0ffa0c7fe3b
---

## Statement

Let $F_{B,k}=\sum_{l\le s}c_l\tau_l$ with full-support phases $\tau_l$ of bilinear forms $M^{(l)}\in\mathrm{Sym}_n(\mathbb F_2)$, and let $\lambda$ be the least eigenvalue of the matrix $(\mathbb E_y\overline{\tau_l}\tau_{l'})_{l,l'}$. Then $s\ge\lambda/F(D^n_k)$. If $\mathrm{rk}(M^{(l)}+M^{(l')})\ge2\log_2(2s)$ for all $l\ne l'$, then $s>1/(2F(D^n_k))$. For $k=3$ and $n\ge10$ this reads $s>\frac4{225}\binom n3$, for every $B$.

## Description

A natural subclass with a cubic bound at $k=3$. Every full-support decomposition of $F_{B,3}$ with at most $\frac4{225}\binom n3$ terms has two phases at rank distance below $2\log_2(2s)$. It uses the correlation with $F$ itself in place of the peak, so it gains the full $\binom nk$ also at generic $B$, where the peak is small (S4504). If $\lambda\ge s^{-\theta}$ then $s\ge F(D^n_k)^{-1/(1+\theta)}$, superquadratic for $\theta<\frac k2-1$.

Proof. $\binom nk=\mathbb E|F|^2\ge\lambda\|c\|_2^2$. $F\binom nk^{-1/2}$ is Clifford-equivalent to $D^n_k$ and the $\tau_l$ are unit stabilizer states, so $|\mathbb E\bar F\tau_l|^2\le\binom nkF(D^n_k)$. Cauchy-Schwarz on $\binom nk=\sum_lc_l\mathbb E\bar F\tau_l$ gives $s\ge\lambda/F$. The mean of $\bar\tau_l\tau_{l'}$ has modulus $0$ or $2^{-\mathrm{rk}/2}$ (S3505), and Gershgorin gives $\lambda>\frac12$. S0063 gives the constant at $k=3$. This is the Walsh form of S1710.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 6 (Proposition 6.1).

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T12.md`): Correct. Clifford invariance of $F$, Cauchy-Schwarz chain, S3505(3) at $J=[n]$, Gershgorin $\lambda\ge\frac{s+1}{2s}$, and $\frac1{2F}=\frac4{225}\binom n3$ from S0063 all check; $\lambda=0$, $s=1$, $k=0$ fine. |
- 2026-10-31 The route through $\lambda^*(V)$ alone is closed by S4541; use $\tau(V)$ of S4547.
