---
id: S41163
aliases: [S41163]
kind: theorem
title: Pauli-energy support geometry, image-span fidelity bound, and self-dual LP, Kerdock span-average, and S4541 coefficient-weighted barriers
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S3505, S4456, S4532, S4541, S42129]
assumes: []
concludes: []
related: [S40648, S40885, S40888]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [barrier, pauli-spectrum, fidelity, full-support, linear-programming, kerdock, chain, round62]
lean:
statement_sha: f26281e59bc499e2
---

## Statement

Let $\Phi=(\phi_1,\dots,\phi_s)\subseteq\mathcal P_{\mathrm{fs}}$ on $\mathbb F_2^n$ have symmetric matrices $B_1,\dots,B_s\in\mathrm{Sym}_n(\mathbb F_2)$, and put $L_j:=\{(a,B_ja):a\in\mathbb F_2^n\}\le\mathbb F_2^{2n}$, $r_{jk}:=\mathrm{rank}(B_j+B_k)$, $E_f(a,b):=|\langle f|X^aZ^b|f\rangle|^2$, and $S_f(B):=\mathbb E_{a\in\mathbb F_2^n}[E_f(a,Ba)]$.

1. *(Pauli-energy support geometry and image-span fidelity bound):* For every unit vector $f=\sum_{j=1}^sc_j\phi_j\in\mathrm{span}(\Phi)$, there exist $v_{jk}\in\mathbb F_2^n$ such that $\mathrm{supp}(E_f)\subseteq\bigcup_{j=1}^sL_j\cup\bigcup_{1\le j<k\le s}((0,v_{jk})+L_j+L_k)$ with $\dim(L_j+L_k)=n+r_{jk}$, and for each $j\in[s]$ the distribution $p_j(d):=|\langle\chi_d\phi_j,f\rangle|^2$ is supported inside $\{0\}\cup\bigcup_{k\ne j}(v_{jk}+\mathrm{Im}(B_j+B_k))$, giving
   $$F_{\mathrm{lin}}(\Phi;f)\ \ge\ S_f(B_j)\ \ge\ \frac1{1+\sum_{k\ne j}2^{r_{jk}}}\ \ge\ \frac1{s\cdot2^{r_{\mathrm{span}}(\Phi)}},\qquad r_{\mathrm{span}}(\Phi):=\dim\Big(\sum_{k=1}^s\mathrm{Im}(B_k+B_1)\Big).$$
2. *(Self-dual support-LP barrier):* The isotropic table $E_{\mathrm{iso}}(a,b):=\mathbf 1_{(0,0)}+\frac1{2^n+1}\mathbf 1_{(a,b)\ne(0,0)}$ satisfies $E_{\mathrm{iso}}>0$, $E_{\mathrm{iso}}(0,0)=1$, exact symplectic self-duality $2^{-n}\sum_{a,b}(-1)^{a\cdot d+b\cdot c}E_{\mathrm{iso}}(a,b)=E_{\mathrm{iso}}(c,d)$, and $\mathbb E_a[E_{\mathrm{iso}}(a,Ba)]=\frac2{2^n+1}<2^{1-n}$ for every $B\in\mathrm{Sym}_n(\mathbb F_2)$. Whenever at least one pair satisfies $r_{jk}=n$ (already at $s=2$ for $(1,\phi_{\mathrm{bent}})$ and on [[S4532]] and all its tensor powers), $\bigcup_{j,k}((0,v_{jk})+L_j+L_k)=\mathbb F_2^{2n}=\mathrm{supp}(E_{\mathrm{iso}})$, so non-negativity + self-duality + Pauli-energy support containment cannot certify $\max_BS_f(B)>\frac2{2^n+1}$.
3. *(Kerdock span-average and [[S4541]] coefficient-weighted barriers):*
   - (a) For every $s\ge2$ and $n\ge s-1$, taking $B_1=0$ and $B_j(x,y)=\mathrm{Tr}_{\mathbb F_{2^n}/\mathbb F_2}(\alpha_jxy)$ for $s-1$ $\mathbb F_2$-linearly independent $\alpha_2,\dots,\alpha_s\in\mathbb F_{2^n}$ ([[S4456]]) yields $\mathcal B:=\mathrm{span}_{\mathbb F_2}\{B_1,\dots,B_s\}$ of size $2^{s-1}$ in which every nonzero $B\in\mathcal B$ has rank $n$; at $f=\phi_1=1$ ($F_{\mathrm{lin}}=F_{\mathrm{fs}}=1$), $\mathbb E_{B\in\mathcal B}[S_1(B)]=2^{-(s-1)}+(1-2^{-(s-1)})2^{-n}$ (and perturbing by $\epsilon\sum_{j=2}^s\phi_j$ keeps all $c_j\ne0$ with $\mathbb E_{B\in\mathcal B}[S_{f_\epsilon}(B)]=2^{-(s-1)}+O(2^{-n}+\epsilon)$).
   - (b) On [[S4541]]'s two-arm chain $F_L$ ($s=2L$, $L\ge1$) with $n=(u(x)-u(y))/\|u(x)-u(y)\|=\sum_{j=1}^sc_j\phi_j$, each $1\le k\le L$ satisfies
     $$S_n(B_k(x))\ =\ S_n(B_k(y))\ =\ \frac{2^{-(L-k)}+2^{-(L+k)}+(-4\cdot2^k+6-4\cdot2^{-k})2^{-2L}}{4(1-2^{-L})^2},$$
     while $|c_k|^2\propto 2^{-k}$, so $\frac{\sum_{j=1}^s|c_j|^2S_n(B_j)}{\sum_{j=1}^s|c_j|^2}<\frac s2\,2^{-s/2}$ even though $S_n(B_L)\ge\frac14(1-2^{-L})^2$ and $F_{\mathrm{lin}}(F_L;n)=\frac{1-2^{-L}}2\ge\frac14$.

## Description

Elementary structural analysis and barrier catalogue for Pauli-energy graph attacks on [[S40648]] (`FID^{\mathrm{fs}}_\gamma`) and [[S40888]] (`FID^{\mathrm{lin}}_\gamma`) via [[S41001]](2):
- Clause (1) characterizes the exact Pauli-energy support via [[S3505]] and yields the image-span fidelity lower bound $(s\cdot 2^{r_{\mathrm{span}}(\Phi)})^{-1}$ via Cauchy--Schwarz on $p_j$.
- Clause (2) proves that pure Delsarte / LP bounds using only $E\ge0$, $E(0,0)=1$, symplectic self-duality, and support containment in $\bigcup_{j,k}((0,v_{jk})+L_j+L_k)$ cannot beat $2/(2^n+1)$ whenever a single pair has full-rank difference (e.g. $s=2$ or [[S4532]]).
- Clause (3) rules out two natural averaging strategies over $\{B_1,\dots,B_s\}$: uniform averaging over $\mathrm{span}\{B_1,\dots,B_s\}$ fails at $2^{-(s-1)}$ on Kerdock trace spaces (even on $f\approx 1$), while coefficient-weighted averaging $\sum |c_j|^2 S_f(B_j)/\sum|c_j|^2$ fails at $\frac s2 2^{-s/2}$ on [[S4541]] because heavy coefficients ($|c_k|^2\propto2^{-k}$) anti-correlate exponentially with $S_n(B_k)=\Theta(2^{-(L-k)})$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.4 (Theorem 4).

## History

- 2026-11-25 created in round 62 by line 20.
- 2026-12-02 `uses` repointed from S41001 to S42129 (agent C, PR 27). S42129 carries clauses 2-3 of S41001 word for word and is refereed; this card does not use the corrected last sentence of clause 1.
