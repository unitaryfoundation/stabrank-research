---
id: S41164
aliases: [S41164]
kind: proposition
title: Explicit polynomial separations between F_lin(Phi; f) and F_fs(f) - s^(-log_3 4) on F2^(2t) and quadratic s^(-2) on F2^(6t) from S4532
status: refereed
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S3505, S4532, S42129]
assumes: []
concludes: []
related: [S40648, S40888, S41163]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [separation, fidelity, full-support, linear-shift, gadget, round62]
lean:
statement_sha: d45c0e70f9207eaf
---

## Statement

1. On $\mathbb F_2^2$, the three full-support $\mathbb Z_4$-quadratic phases $\phi_1(x)=(-i)^{x_1+x_2}$, $\phi_2(x)=i^{x_1+2x_2+2x_1x_2}$, and $\phi_3(x)=i^{3x_1+2x_1x_2}$ all have rank-$2$ symmetric matrices and satisfy $1=i\phi_1+\frac{1-i}2\phi_2+\frac{1-i}2\phi_3$. Their $t$-fold tensor powers ($n=2t$, $s=3^t$) form a list $\Phi_t$ with $1\in\mathrm{span}(\Phi_t)$ satisfying $F_{\mathrm{fs}}(1)=1$ yet $F_{\mathrm{lin}}(\Phi_t;1)=4^{-t}=s^{-\log_34}$.
2. Let $B_0\in\mathrm{Sym}_6(\mathbb F_2)$ have diagonal $(1,0,0,0,0,0)$ and off-diagonal pairs $(0,3),(1,2),(1,4),(2,3),(4,5)$ (so $D_{B_0}|x\rangle=i^{x_0+2(x_0x_3+x_1x_2+x_1x_4+x_2x_3+x_4x_5)}|x\rangle$). Applying $H^{\otimes6}D_{B_0}$ to [[S4532]] produces six rank-$6$ full-support phases and one codimension-$1$ stabilizer state $|\tilde\omega_5\rangle$ supported on $w^\perp=\{x_1+x_2+x_3=0\}$ with rank-$5$ symmetric matrix on $w^\perp$. Splitting $\mathbb F_2^6=w^\perp\oplus\mathbb F_2e_1$ ($x=y+te_1$, $t=w\cdot x$) and setting $\psi_+(y+te_1):=2^{-1/2}\cdot8\tilde\omega_5(y)\,i^t$ and $\psi_-(x):=(-1)^{w\cdot x}\psi_+(x)$ expands $8\tilde\omega_5$ into two rank-$6$ full-support phases, yielding $8$ rank-$6$ full-support phases on $\mathbb F_2^6$ spanning $1$. Their $t$-fold tensor powers ($n=6t$, $s=8^t$) form a list $\Psi_t$ with $1\in\mathrm{span}(\Psi_t)$ satisfying $F_{\mathrm{fs}}(1)=1$ yet $F_{\mathrm{lin}}(\Psi_t;1)=64^{-t}=s^{-2}$.

## Description

Elementary explicit calibrations separating linear-shift fidelity $F_{\mathrm{lin}}(\Phi;f)$ ([[S41001]](3), [[S40888]]) from unrestricted full-support fidelity $F_{\mathrm{fs}}(f)$ ([[S40648]]) at $f=1$. Clause (1) is verifiable by hand on $4$ points; Clause (2) transforms [[S4532]] via a single explicit diagonal Clifford $D_{B_0}$ and Hadamard $H^{\otimes 6}$ followed by a rank-boosting direct-product extension $M_5\oplus(1)$ on $w^\perp\oplus\mathbb F_2e_1$, achieving an exact quadratic gap $F_{\mathrm{lin}}=s^{-2}$ vs $F_{\mathrm{fs}}=1$ (and hence linear-shift extent $\ge s^2$ vs $\xi_{\mathrm{fs}}(1)=1$).

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.5 (Proposition 5).

## History

- 2026-11-25 created in round 62 by line 20.
- 2026-12-02 `uses` repointed from S41001 to S42129 (agent C, PR 27). S42129 carries clauses 2-3 of S41001 word for word and is refereed; this card does not use the corrected last sentence of clause 1.
