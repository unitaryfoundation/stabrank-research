---
id: S40886
aliases: [S40886]
kind: theorem
title: Gram-matrix barrier, exact Pauli-energy equivalence for FID_fs_gamma, and linear-shift fidelity F_lin linked to E-AND
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2322, S3505, S4271, S4541, S39561]
assumes: []
concludes: []
related: [S39784, S40640, S40648, S40885, S40888, S40889]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: []
superseded_by: S41001
tags: [barrier, gram, fidelity, full-support, pauli-spectrum, AND, NORM-BASED, round62]
lean:
statement_sha: 42e63631c0e95ddd
---

## Statement

1. *(Gram-matrix / inside-span barrier for [[S40648]]):* On the two-arm chain $V_L=\mathrm{span}(F_L)$ of [[S4541]] ($s=2L$, $L\ge1$), the unit vector $n=(u(x)-u(y))/\|u(x)-u(y)\|\in V_L$ satisfies
   $$\max_{\psi\in V_L\cap\mathcal P_{\mathrm{fs}}}|\langle\psi,n\rangle|^2=\frac{2^{-L-2}}{1-2^{-L}}<2^{-s/2},\qquad\max_{\sigma\in V_L\cap\mathrm{Stab}_n}|\langle\sigma,n\rangle|^2=\frac{2^{-L}}{1-2^{-L}}\le2^{1-s/2},$$
   yet $F_{\mathrm{fs}}(n)\ge|\langle\psi_L(x),n\rangle|^2=\frac1{2(1-2^{-L})}>\frac12$ (witnessed by $\psi_L(x)\notin V_L$). Thus no lower bound using only the Gram matrix $G(\Phi)$ (or all stabilizer overlaps inside $\mathrm{span}(\Phi)$) can prove $F_{\mathrm{fs}}(f)\ge2^{-o(s)}$.
2. *(Exact Pauli-energy reformulation):* For every unit vector $f$ on $\mathbb F_2^n$ and every $B\in\mathrm{Sym}_n(\mathbb F_2)$, setting $E_f(a,b):=|\langle f|X^aZ^b|f\rangle|^2$,
   $$\sum_{d\in\mathbb F_2^n}|\langle\psi_{B,d},f\rangle|^4=\mathbb E_{a\in\mathbb F_2^n}\big[E_f(a,Ba)\big],\qquad F_{\mathrm{fs}}(f)^2\le\max_{B\in\mathrm{Sym}_n(\mathbb F_2)}\mathbb E_{a\in\mathbb F_2^n}\big[E_f(a,Ba)\big]\le F_{\mathrm{fs}}(f).$$
3. *(Linear-shift fidelity $F_{\mathrm{lin}}$ and exact link to [[S39784]]):* For $\Phi=(\phi_1,\dots,\phi_s)\subseteq\mathcal P_{\mathrm{fs}}$ (with symmetric matrices $B_1,\dots,B_s$) and unit $f\in\mathrm{span}(\Phi)$, define $F_{\mathrm{lin}}(\Phi;f):=\max_{1\le j\le s}\max_{d\in\mathbb F_2^n}|\langle\chi_d\phi_j,f\rangle|^2\le F_{\mathrm{fs}}(f)$.
   - (a) If $1=\sum_{j=1}^sc_j\phi_j$ satisfies $F_{\mathrm{lin}}(\Phi;1)=2^{-\min_j\mathrm{rank}(B_j)}\le2^{-R}$, then $s\ge E_\infty(R):=\lim_{w\to\infty}E'(w,w-R)$ ([[S39561]]). Conversely, for every $d\ge1$ and $s=E_\infty(d)$, there exist $n\ge d$ and $r\le2s-1$ full-support phases $\widetilde\Phi$ on $\mathbb F_2^n$ with $1\in\mathrm{span}(\widetilde\Phi)$ and $F_{\mathrm{lin}}(\widetilde\Phi;1)\le2^{-(d-\log_2(2s))}$.
   - (b) *(NORM-BASED):* Unconditionally, for every $n\ge1$, $s\ge1$, $\Phi\subseteq\mathcal P_{\mathrm{fs}}$ of size $s$, and unit $f\in\mathrm{span}(\Phi)$, $F_{\mathrm{lin}}(\Phi;f)\ge2^{-12\sqrt{s\log_2(2s)}}$.

## Description

NORM-BASED (for (3)(b); (1), (2), and (3)(a) are elementary). Maps out the exact landscape around [[S40648]] (FID$^{\mathrm{fs}}_\gamma$):
- Clause (1) rules out any proof of [[S40648]] based purely on the $s\times s$ Gram matrix $G(\Phi)$ ($1=c^*Gc$, $\|Gc\|_\infty\le\sqrt\delta$): any valid proof must synthesize a correlating phase outside $\mathrm{span}(\Phi)$.
- Clause (2) proves an exact Parseval equivalence (with identical exponent $\gamma$) between [[S40648]] and capturing Pauli energy along a symmetric graph $(a,Ba)$.
- Clause (3) introduces the linear-shift fidelity $F_{\mathrm{lin}}(\Phi;f)$ (which heals [[S4541]] and [[S40640]] from $<2^{-s/2}$ to $>1/2$ using only character shifts $\chi_d\phi_j$ of the $s$ generating phases, and is unconditionally $\ge2^{-12\sqrt{s\log_2(2s)}}$ by tracking rank-$\le2$ quadratic-form shifts through [[S4271]]), and proves its exact equivalence at $f=1$ with the support-dimension AND problem $E_\infty(d)$ of [[S39784]]. Motivates [[S40888]] and [[S40889]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.7 (Theorem 7).

## History

- 2026-11-25 created in round 62 by line 13.
