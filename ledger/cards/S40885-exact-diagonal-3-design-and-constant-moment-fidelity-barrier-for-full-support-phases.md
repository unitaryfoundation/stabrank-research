---
id: S40885
aliases: [S40885]
kind: theorem
title: Exact diagonal 3-design and constant-moment fidelity barrier for full-support Z4-quadratic phases P_fs
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2321, S3505]
assumes: []
concludes: []
related: [S40648, S40886]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: [attacks/round62-dicke-beyond-32-25/16-referee-13.md]
superseded_by:
tags: [barrier, full-support, quadratic-phases, design, moments, fidelity, round62]
lean:
statement_sha: 428dca311c43c7f4
---

## Statement

Let $\mathcal P_{\mathrm{fs}}=\{\psi_{B,d}:B\in\mathrm{Sym}_n(\mathbb F_2),\,d\in\mathbb F_2^n\}$ be the set of all $2^{\binom{n+1}2+n}$ normalized full-support $\mathbb Z_4$-quadratic phase rays on $\mathbb F_2^n$, and for $f:\mathbb F_2^n\to\mathbb C$ put $\mathcal M_{2t}^{\mathrm{fs}}(f):=\mathbb E_{\psi\in\mathcal P_{\mathrm{fs}}}[|\langle\psi,f\rangle|^{2t}]$. Then:

1. *(Exact diagonal $3$-design):* For $t\in\{1,2,3\}$ and all $x_1,\dots,x_t,y_1,\dots,y_t\in\mathbb F_2^n$,
   $$\mathbb E_{\psi\in\mathcal P_{\mathrm{fs}}}\Big[\prod_{a=1}^t\overline{\psi(x_a)}\psi(y_a)\Big]\ =\ \mathbf 1\big[\{x_1,\dots,x_t\}=\{y_1,\dots,y_t\}\text{ as multisets}\big].$$
   Consequently $\mathcal M_2^{\mathrm{fs}}(f)=2^{-n}\|f\|_2^2$, $\mathcal M_4^{\mathrm{fs}}(f)=2^{-2n}(2\|f\|_2^4-2^{-n}\|f\|_4^4)$, and $\mathcal M_6^{\mathrm{fs}}(f)=2^{-3n}(6\|f\|_2^6-9\cdot2^{-n}\|f\|_2^2\|f\|_4^4+4\cdot2^{-2n}\|f\|_6^6)$, matching i.i.d. uniform $U(1)$ phases identically.
2. *(Design break at $t=4$ and exact closed form for all $t\ge1$ at $f=1$):* On every affine $3$-flat $E=X\sqcup Y$ (even/odd parity split), $\prod_{x\in X}\overline{\psi(x)}\prod_{y\in Y}\psi(y)=1$ identically for all $\psi\in\mathcal P_{\mathrm{fs}}$ (seeing Gowers $U^3$). For every $n\ge1$ and $t\ge1$,
   $$\mathcal M_{2t}^{\mathrm{fs}}(1)\ =\ 2^{-nt}\sum_{k=0}^{\min(t-1,n)}\Big(\prod_{j=0}^{k-1}\frac{(1-2^{j-n})(2^{t-1}-2^j)}{2^k-2^j}\Big)2^{\binom k2}\ \le\ 4t\,2^{\binom{t-1}2-nt}$$
   (with $2^{4n}\mathcal M_8^{\mathrm{fs}}(1)\to30$ as $n\to\infty$, versus $4!=24$ for i.i.d. $U(1)$ phases).
3. *(Constant-moment barrier for [[S40648]]):* Since $\mathcal M_{2t}^{\mathrm{fs}}(2^{n/2}\delta_0)=2^{-nt}$ while any unit vector $f$ with $F_{\mathrm{fs}}(f)\le\delta$ obeys $\mathcal M_{2t}^{\mathrm{fs}}(f)\le\delta^{t-1}2^{-n}$, no uniform moment inequality $\mathcal M_{2t}^{\mathrm{fs}}(f)$ of order $t\ge2$ can certify $F_{\mathrm{fs}}(f)\ge2^{-Cs^\gamma}$ whenever $n>\frac{t-2}2+Cs^\gamma+\frac{\log_2(4t)}{t-1}$ — failing already at $s=1$ ($f=1$, $F_{\mathrm{fs}}(1)=1$).

## Description

Elementary structural theorem and barrier against uniform-moment attacks on [[S40648]] (FID$^{\mathrm{fs}}_\gamma$). Shows that averaging $|\langle\psi,f\rangle|^{2t}$ uniformly over all full-support quadratic phases $\mathcal P_{\mathrm{fs}}$ reproduces i.i.d. random $U(1)$ phases identically at $t=1,2,3$ (exact diagonal 3-design), breaks at $t=4$ on affine 3-flats (Gowers $U^3$), and still cannot beat $F_{\mathrm{fs}}\ge\Omega_t(2^{-n})$ for any moment order $t=o(n)$ because $|\mathcal P_{\mathrm{fs}}|=2^{\Theta(n^2)}$ dilutes even a single phase $f=1$ to $\mathcal M_{2t}^{\mathrm{fs}}(1)\le4t\,2^{\binom{t-1}2-nt}$. Any spectral attack on [[S40648]] must therefore weight $\psi$ using structure from the $s$ generating phases $\Phi$ (cf. [[S40886]], [[S40888]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.6 (Theorem 6).

## History

- 2026-11-25 created in round 62 by line 13.
