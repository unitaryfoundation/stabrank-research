---
id: S47023
aliases: [S47023]
kind: theorem
title: Barrier - a Pauli-corrected rotation walk of m+1 product states on one geodesic chain, with corrections in an isotropic group anticommuting with the axes, has Gram floor 1 - sqrt(1 - 2^(-m)) < 2^(-m), and a coherent returning rotation walk of 3m+1 states containing it has floor at most 2^(-m); both have orthonormal frames of m+1 states
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S45301-drifting-chains
uses: [S0001, S44620, S46060]
assumes: []
concludes: []
related: [S47024, S47021, S47022, S45301, S45220, S44101, S46620]
proofs: [attacks/auto-S45301-drifting-chains/README.md#01-agent-walks]
referees: [attacks/auto-S45301-drifting-chains/referees.md#04-referee-s47023]
superseded_by:
tags: [conditioning, gram, superspace, stabilizer-geometry, rotation-walk, barrier]
lean:
statement_sha: eb4cf3c8c07fc297
---

## Statement

Let $1\le m\le n$, $R_P=(I-iP)/\sqrt2$, and on $n$ qubits put $\theta_j=|{+}\rangle^{\otimes j}|0\rangle^{\otimes(n-j)}$ ($0\le j\le m$), $\psi_s=|{+}\rangle^{\otimes s}|1\rangle|0\rangle^{\otimes(n-s-1)}$ ($0\le s\le m-1$) and $\psi_m=\theta_m$.
1. $\psi_{s+1}=Q_sR_{Y_{s+1}}\psi_s$ with $Q_s=-Z_{s+1}X_{s+2}$ for $s\le m-2$ and $Q_{m-1}=-Z_m$; and $\psi_t=X_{t+1}\theta_t$ ($t<m$), where $\theta_{t+1}=R_{Y_{t+1}}\theta_t$. The stabilizer Lagrangian of $\psi_t$ is $\langle X_1,\dots,X_t,Z_{t+1},\dots,Z_n\rangle$, so $D(L_{\psi_i},L_{\psi_j})=|i-j|$ for all $i,j\le m$.
2. The Gram matrix of $\psi_0,\dots,\psi_m$ has smallest eigenvalue $1-\sqrt{1-2^{-m}}\in[2^{-m-1},2^{-m}]$, while the Gram matrix of $\theta_0,\dots,\theta_m$ has all eigenvalues in $[3-2\sqrt2,3+2\sqrt2]$.
3. $\{\psi_0,\dots,\psi_{m-1},|0^n\rangle\}$ is orthonormal and $\psi_m=\sum_{s<m}2^{-(m-s)/2}\psi_s+2^{-m/2}|0^n\rangle$.
4. Let $V_s=Z_{s+1}X_{s+2}$ ($s\le m-2$), $V_{m-1}=Z_m$. The rotation walk $\phi_0=\psi_0$, $\phi_{3s+1}=R_{Y_{s+1}}\phi_{3s}$, $\phi_{3s+2}=R_{V_s}\phi_{3s+1}$, $\phi_{3s+3}=R_{V_s}\phi_{3s+2}$ ($0\le s<m$) has $\phi_{3s}=i^s\psi_s$, every step of Lagrangian distance $1$ with overlap of modulus $2^{-1/2}$, $L_{\phi_{3s+3}}=L_{\phi_{3s+1}}$, smallest Gram eigenvalue at most $2^{-m}$, and span of dimension $m+1$ equal to the span of the orthonormal list of item 3.

## Description

What it says. The cumulative corrections $\psi_t=X_{t+1}\theta_t$ lie in the isotropic $H=\langle x_1,\dots,x_m\rangle$ (the step corrections $Q_s$ have vectors $z_{s+1}+x_{s+2}$ or $z_m$), but each axis $y_{t+1}$ anticommutes with $x_{t+1}$, so [[S47022]] does not apply. The list is not its own frame although every segment is geodesic: the mechanism of [[S46060]](2) (the walk is its own frame) fails for corrected walks. The support pattern is a star ($\psi_m$ meets all, the others are pairwise orthogonal). Item 4 shows that coherent walks that return can be exponentially ill-conditioned, $\lambda_{\min}\le2^{-(K-1)/3}$ with $K=3m+1$ states, and still have orthonormal frames.

What it does not say. Ill-conditioning of a walk is no evidence against [[S45301]]: these walks have orthonormal frames of $m+1$ states, hence small extent. By [[S46620]](3) and [[S47024]], only list adversaries with large extent could refute S45301; the known extent adversary [[S42214]] ($k^{1.263}$) carries over to walks but is polynomial.

## Evidence

`attacks/auto-S45301-drifting-chains/README.md#01-agent-walks`, Section 3 (Proposition 5) and Section 4; hand check at $m=1,2$.

## History

- 2026-12-07 created by agent B (claim PR 206) from the round's agent file 01.
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`04-referee-S47023.md`): every item verified by explicit computation, with $m=1$ and $m=n=2$ by hand; spectrum exactly $1\pm\sqrt{1-2^{-m}}$ and $1$. Remarks: the $\theta$ window follows from [[S46060]](2) letting $\tau\to\infty$ (or from the symbol of the Kac–Murdock–Szegő matrix); the span in item 4 is equal, not only contained, since $\psi_0,\dots,\psi_m$ are independent; the step overlaps in item 4 are exactly $2^{-1/2}$; the Description now says that it is the cumulative corrections that lie in $H$. Reference to the deprecated [[S47021]] replaced by [[S46620]] and [[S47024]].
