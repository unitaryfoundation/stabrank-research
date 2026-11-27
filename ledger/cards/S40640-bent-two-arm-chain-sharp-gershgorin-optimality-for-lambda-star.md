---
id: S40640
aliases: [S40640]
kind: theorem
title: Bent two-arm chain - sharp Gershgorin optimality for pairwise-overlap leaf tests on lambda_min and lambda* while tau <= s + 1
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S3505, S4460, S4540, S4547]
assumes: []
concludes: []
related: [S4456, S4461, S4541, S4544, S4580, S40641]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [barrier, gram, conditioning, phase-basis, leaf-test, chain, full-support, round62]
lean:
statement_sha: 5a96081fa5cd88ee
---

## Statement

For every even integer $d\ge2$ and every integer $L\ge1$, let $q(u)=\sum_{j=1}^{d/2}u_{2j-1}u_{2j}$ on $\mathbb F_2^d$ and $\theta_a(u)=(-1)^{q(u)+a\cdot u}$ ($a\in\mathbb F_2^d$). On $(\mathbb F_2^d)^L$ with blocks $x=(x^{(1)},\dots,x^{(L)})$, define $\psi_0=1$, $\psi_k(x)=\prod_{j=1}^k\theta_0(x^{(j)})$, $B_{k,a}(x)=\psi_{k-1}(x)\theta_a(x^{(k)})$, $e_{k,b}(x)=\psi_{k-1}(x)(-1)^{b\cdot x^{(k)}}$ ($1\le k\le L$, $a,b\in\mathbb F_2^d\setminus\{0\}$), $A_{d,L}=\mathrm{span}\{B_{k,a}\}$, and $C_{d,L}=\mathrm{span}(1,A_{d,L})$. On $(\mathbb F_2^d)^L\times(\mathbb F_2^d)^L$ with variables $(x,y)$, put $V_{d,L}=A_{d,L}(x)+A_{d,L}(y)$ and $F_{d,L}=\{B_{k,a}(x)\}\cup\{B_{k,a}(y)\}$, of size $s=2L(2^d-1)$. Then:

1. $\dim V_{d,L}=s$, all $s$ functions in $F_{d,L}$ are real quadratic phases, each arm is orthonormal, every cross-arm pair has overlap $|\langle B_{k,a}(x),B_{l,b}(y)\rangle|=2^{-d(k+l)/2}\le2^{-d}$ (alternating form rank $d(k+l)\ge2d$), and $G(F_{d,L})$ has exact eigenvalues $2^{-dL}$, $2-2^{-dL}$, and $1$ (multiplicity $s-2$).
2. Every full-support phase in $V_{d,L}$ lies in $A_{d,L}(x)\cup A_{d,L}(y)$, whence $2^{-dL}\le\lambda^*(V_{d,L})\le\frac s2\,2^{-dL}$. For $L\ge2$, every stabilizer state in $V_{d,L}$ lies in $A_{d,L}(x)\cup A_{d,L}(y)\cup(A_{d,1}(x)+A_{d,1}(y))$, and every normalized stabilizer basis of $V_{d,L}$ has $\lambda_{\min}\le s\,2^{-d(L-1)}$.
3. $W_{d,L}=C_{d,L}(x)+C_{d,L}(y)\supseteq V_{d,L}$ has the orthonormal real-phase basis $\{1\}\cup\{e_{k,b}(x)\}\cup\{e_{k,b}(y)\}$ of dimension $s+1$, so $\tau(V_{d,L})\le s+1$.
4. Consequently, for every integer $s\ge64$ and every $\mu\in(16/s,1/4]$, setting $d=2\lceil\frac12\log_2(1/\mu)\rceil$ and $L=\lfloor\frac s{2(2^d-1)}\rfloor\ge2$ gives a real quadratic phase span $V_{d,L}$ of dimension $s'\in(\frac23s,s]$ whose canonical basis has max pairwise overlap $2^{-d}\le\mu$ and $\tau(V_{d,L})\le s'+1$, yet $\lambda^*(V_{d,L})\le\frac s2\,2^{-\frac{\mu s}{16}\log_2(1/\mu)}$.

## Description

Extends the two-arm chain [[S4541]] from single-bit $\mathbb Z_4$ steps to $d$-bit real bent-function steps, and settles (negatively) the pairwise-overlap leaf-test question of round 40 (`M01-report.md` Next step) across the entire sub-Gershgorin window $\mu\in(s^{-1},s^{-1/2})$ left open by the Kerdock family [[S4456]]. For any pairwise-overlap threshold $\mu(s)=\omega(1/s)$ (even $\mu=(\log s)/s$), $\lambda^*(V_{d,L})=s^{-\omega(1)}$ over all phase bases (and all stabilizer bases), while adding the single hub $1$ yields an exact orthonormal phase basis ($\tau\le s+1$). Thus Gershgorin's $\mu=O(1/s)$ (rank scale $2\log_2 s$) is asymptotically optimal for any leaf test concluding $\lambda_{\min}\ge s^{-O(1)}$ or $\lambda^*\ge s^{-O(1)}$ from pairwise overlaps alone.

Proof idea: on each $d$-bit bent block, $1=2^{-d/2}\theta_0+\sum_{a\ne0}\widehat{\theta_0}(a)\theta_a$ iterates to $1=2^{-dL/2}\psi_L+u$ with $\|u\|^2=1-2^{-dL}$ and cross-arm Gram matrix $ww^T$. The two-circle / square argument of [[S4541]] forces any cross-arm phase to use a character in $C_{d,L}$, which must live on block $1$, where orthogonality to $\psi_L$ forces real ratio $\mu/\nu=\pm1$, contradicting $\nu'=\pm i\nu$. Hence every phase basis splits across the two arms, and testing $n=u(x)-u(y)$ bounds $\lambda^*(V_{d,L})\le\frac s2\,2^{-dL}$ without classifying intra-arm phases.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.1 (Theorem 1).

## History

- 2026-11-25 created in round 62 by line 07.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
