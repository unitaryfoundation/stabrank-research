---
id: S42215
aliases: [S42215]
kind: theorem
title: Exact stabilizer-code capture laws for W-towers, pure Dicke states and T^(x)n, and multi-code hull capture of W_m (corrects the remarks of S41560)
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S41560-referee-code-capture
uses: [S0001, S0004, S0040, S2300, S4090, S41160]
assumes: []
concludes: []
related: [S41560, S0062, S39060, S41321, S4300, S4550, S41443, S41444, S42040]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md, attacks/auto-S41560-referee-code-capture/03-successor-S42215.md]
referees: [attacks/auto-S41560-referee-code-capture/01-referee-a-d.md, attacks/auto-S41560-referee-code-capture/02-referee-b-c.md]
superseded_by:
tags: [stabilizer-code, capture, W-state, W-tower, Dicke, magic-state, T-state, multi-code-hull]
lean:
statement_sha: bc909fe8e395a4ef
---

## Statement

For a unit vector $|\hat\Psi\rangle\in(\mathbb C^2)^{\otimes n}$ and an integer $k_0\ge0$ let
$$\kappa(k_0,\hat\Psi):=\max\big\{\|P_{\mathcal C}|\hat\Psi\rangle\|_2^2:\ \mathcal C\subseteq(\mathbb C^2)^{\otimes n}\text{ a stabilizer code with }\dim\mathcal C\le2^{k_0}\big\}.$$
- **(a)** For every $m\ge1$, every unit $|\hat\Phi\rangle$ on a finite qubit set $R$ disjoint from $C$ ($|C|=m$) and every $k_0\ge0$, $\kappa(k_0,|\hat W_m\rangle_C\otimes|\hat\Phi\rangle_R)\le\max_{0\le\Delta\le k_0}\frac{\Delta+9/4}m\,\kappa(k_0-\Delta,|\hat\Phi\rangle_R)$. Consequently, for all $J\ge1$, $m_1,\dots,m_J\ge1$ and $k_0\ge0$, $\kappa(k_0,|\hat W_{m_1}\rangle\otimes\cdots\otimes|\hat W_{m_J}\rangle)\le\max\{\prod_{r=1}^J\frac{\Delta_r+9/4}{m_r}:\ \Delta_r\ge0,\ \sum_r\Delta_r\le k_0\}$, and $\kappa(k_0,\widehat{W_m^{\otimes J}})\le\big(\frac{k_0/J+9/4}m\big)^J$, with equality at $k_0=0$ for $m\ge3$. For $0\le k_0\le Jm-1$ a product of computational-flat $Z$-type codes of total dimension at most $2^{k_0}$ captures exactly $\big(\frac{\lfloor k_0/J\rfloor+1}m\big)^J$ of $\widehat{W_m^{\otimes J}}$.
- **(b)** For all $n\ge2$, $1\le k\le n-1$, $k_*:=\min(k,n-k)$, $c:=k_*/n$ and $0\le k_0\le n$,
$$\kappa(k_0,\hat D^n_k)\le\binom n{k_*}^{-1}\inf_{y\in(0,1)}\Big(\frac{1+y}{y(1-y)}\Big)^{k_*}(1+y)^{k_0}\le\frac{(ek_0/k_*+3+2\sqrt2)^{k_*}}{\binom n{k_*}}\le\Big(\frac{ek_0+(3+2\sqrt2)k_*}n\Big)^{k_*},$$
and, whenever $c\ge1-\frac1{\sqrt2}$, $\kappa(k_0,\hat D^n_k)\le\sqrt{8nc(1-c)}\,2^{-(1-H_2(c))n}(2(1-c))^{k_0}$.
- **(c)** For every unit $|\hat\Phi\rangle$ on a disjoint qubit set and every $k_0\ge0$, $\kappa(k_0,|T\rangle\otimes|\hat\Phi\rangle)\le\max\big(\cos^2(\frac\pi8)\kappa(k_0,\hat\Phi),\kappa(k_0-1,\hat\Phi)\big)$ (second term omitted at $k_0=0$). Consequently $\kappa(k_0,|T\rangle^{\otimes n})=\cos^{2(n-k_0)}(\frac\pi8)$ for all $n\ge1$ and $0\le k_0\le n$.
- **(d)** For every $m\ge1$ and every set $S$ of $r\ge2$ stabilizer states on $m$ qubits, the code merging of [[S41160]](1) at threshold $(2r)^{-1}$ gives stabilizer codes $\mathcal C_1,\dots,\mathcal C_p$ ($p\le r$) whose hull $U:=\mathrm{span}(\bigcup_a\mathcal C_a)$ contains $V:=\mathrm{span}(S)$ and satisfies $\|P_V\hat W_m\|^2\le\|P_U\hat W_m\|^2\le\frac{4(r-1)\log_2(2r)+9/2}m<\frac{4r\log_2(2r)}m$; hence $\mathrm{cap}_r(\hat W_m)\le\frac{4(r-1)\log_2(2r)+9/2}m$. If $\|P_V\hat W_m\|^2<1$, the unit residual $\eta_S:=P_{V^\perp}\hat W_m/\|P_{V^\perp}\hat W_m\|$ is orthogonal to every $s\in S$ and $F_S(\eta_S)\le\frac{\mathrm{cap}_{r+1}(\hat W_m)-\|P_V\hat W_m\|^2}{1-\|P_V\hat W_m\|^2}$; if $\|P_U\hat W_m\|^2<1$, $\eta_U:=P_{U^\perp}\hat W_m/\|P_{U^\perp}\hat W_m\|$ is orthogonal to $U$ and $F_S(\eta_U)\le\frac{(\sqrt{9/(4m)}+\|P_U\hat W_m\|)^2}{1-\|P_U\hat W_m\|^2}$.

## Description

Successor of [[S41560]], whose mathematics both referees confirmed; two remarks in its Statement were false as quantified and are removed here (`03-successor-S42215.md`). (a): the uniform bound and the computational-flat witness differ by $\{k_0/J\}+\frac54$ per block, not always $\frac54$; for any split with $\Delta_r\le m_r-1$ the product witness captures $\prod_r\frac{\Delta_r+1}{m_r}$, so the heterogeneous bound is sharp up to $+\frac54$ per block in that form. (d): the bound is below the capture form $\frac{8r(\log_2m+3)}{3m}$ of [[S0062]] for $2\le r\le2m^{2/3}$, not for every $r\ll m$. Part (c) at $k_0=0$ is the multiplicativity of $F_S$ on $T^{\otimes n}$ and agrees with [[S4550]]; the contraction against an arbitrary $\hat\Phi$ is more general. The large-$c$ bound in (b) uses the MacWilliams-Sloane binomial estimate.

## Evidence

`attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.1; the omitted steps and corrected forms in `attacks/auto-S41560-referee-code-capture/01-referee-a-d.md` ((a6), (d4)), `02-referee-b-c.md` ((c1), (c2)) and `03-successor-S42215.md`.

## History

- 2026-12-02 created by agent E (claim S41560, PR 40) as the successor of S41560. Referees: `01-referee-a-d.md` (fresh, independent of the prover and of referee 30) confirmed every step of (a) and (d), verdict Fixable gap (minor) for the two Statement remarks removed here; `02-referee-b-c.md` (fresh) confirmed (b) and (c), verdict Correct, minor points (citation of the binomial bound, two omitted routine steps, induction range) handled in `03-successor-S42215.md`. Every clause of this Statement is a clause those reports checked.
