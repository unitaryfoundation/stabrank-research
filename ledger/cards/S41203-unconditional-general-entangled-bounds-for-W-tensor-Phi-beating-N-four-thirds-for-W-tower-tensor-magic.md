---
id: S41203
aliases: [S41203]
kind: theorem
title: unconditional general-entangled bounds for W_a tensor Phi and W_m^(x)J tensor Phi breaking N^(4/3) up to N^(3/2)/log N for W-tower tensor magic and Dicke (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0040, S2305, S4300, S39060, S40680, S40689, S40923, S41201]
assumes: []
concludes: []
related: [S37700, S40447, S40920, S40927, S41080, S41204]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md]
referees: [attacks/round62-dicke-beyond-32-25/24-referee-21.md]
superseded_by:
tags: [W-state, W-tower, T-state, Dicke, entangled-terms, lower-bound, polynomial, NORM-BASED, round62]
lean:
statement_sha: 3dc07a91131b8540
---

## Statement

Let $\Phi$ be a nonzero vector on a finite qubit set $R$ with fidelity deficit $L_\Phi:=\log_2(1/F_S(\Phi))>0$ ([[S0040]]), and let $A$ (size $a$) and $C=\bigsqcup_{r=1}^J C_r$ ($|C_r|=m$) be disjoint from $R$.
- (a) (Single-block general-entangled bound.) For every integer $a\ge 1$ with $1\le L_\Phi\le a$,
  $$\chi(W_a\otimes\Phi)\ \ge\ 2^{-12}\,\frac{a^{1/3}\,L_\Phi^{5/3}}{\log_2(2a)}.$$
  In particular, $\chi(W_a\otimes T^{\otimes n})=\Omega\big(a^{1/3}n^{5/3}/\log(2a)\big)$ for all $a\ge n\ge 1$, strictly beating both [[S2305]] and [[S37700]] across $n\ll a\ll n^{13/7}$ and reaching $\Omega(N^{13/9}/\log N)$ in total qubits $N=a+n$ at $a=\lfloor n^{3/2}\rfloor$.
- (b) (Multi-block general-entangled bound.) For all integers $J\ge 1$, $m\ge 16J$, and every nonzero $\Phi$ on $R$ satisfying
  $$\max\!\left(200\log_2(2Jm),\ 20 J m^{-\frac{J}{2(J+1)}}\sqrt{\log_2(2Jm)}\right)\ \le\ L_\Phi\ \le\ Jm,$$
  $$\chi\big(W_m^{\otimes J}\otimes\Phi\big)\ \ge\ 2^{-15}\,\frac{(Jm)^{\frac{J}{2J+1}}\,L_\Phi^{\frac{3J+2}{2J+1}}}{\log_2(2Jm)}.$$
- (c) (General-entangled $W$-tower $\otimes$ magic/Dicke states shatter $N^{4/3}$ up to $N^{3/2}/\log N$.) For every fixed $\beta\in(\frac59,1)$, taking $J=\lfloor m/16\rfloor$ ($N_1=Jm=\Theta(m^2)$), $n=\lfloor N_1^\beta\rfloor$, and total qubit count $N=N_1+n=\Theta(N_1)$,
  $$\chi\big(W_m^{\otimes J}\otimes T^{\otimes n}\big)\ =\ \Omega_\beta\!\left(\frac{N^{\frac{1+3\beta}{2}}}{\log N}\right),\qquad \chi\big(W_m^{\otimes J}\otimes D^n_{\lfloor n/4\rfloor}\big)\ =\ \Omega_\beta\!\left(\frac{N^{\frac{1+3\beta}{2}}}{\log N}\right),$$
  strictly beating every previously known bound ($\max(N^{4/3-o(1)},N^{2\beta}/\log N)$) across the entire open range $\beta\in(\frac59,1)$ and attaining $\Omega(N^{3/2}/\log N)$ at $\beta=\frac23$.

## Description

First unconditional general-entanglement stabilizer rank bounds breaking the $N^{4/3}$ wall (reaching $N^{13/9}/\log N$ for single-block $W_a\otimes T^{\otimes n}$ and $N^{3/2}/\log N$ for multi-block $W_m^{\otimes J}\otimes T^{\otimes n}$ and $W_m^{\otimes J}\otimes D^n_{\lfloor n/4\rfloor}$), with only a single $\log N$ denominator and no $2^{-O(\sqrt{\log N})}$ loss.

Proof idea: inside the single-block ([[S40680]]/[[S40689]]) and multi-block ([[S40923]]) shell engines, choose shell parameter $g:=\lfloor L_\Phi^2/(144\ell)\rfloor\le K$ (guaranteed by [[S2305]](2)), and **keep $X_u$ (resp. $X_{x_*}$) on the RHS together with $M_{r^*}$** so that $\Phi$ on the LHS remains completely unmodified with its original fidelity deficit $L_\Phi$! This gives $r=|S_{\mathrm{mid}}|\le g/2<L_\Phi^2/(64\ell')$ and $16\ell'<L_\Phi<d$, feeding directly into [[S41201]](b) ($K\ge d L_\Phi/(128\ell)$). Clause (c) plugs in $L_{T^{\otimes n}}=\Theta(n)$ ([[S39060]]) and $L_{D^n_{\lfloor n/4\rfloor}}=\Theta(n)$ ([[S4300]]). NORM-BASED via [[S41201]] and [[S2305]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.3 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
