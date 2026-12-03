---
id: S43542
aliases: [S43542]
kind: proposition
title: DD' is a symmetrization constant - for t = d+1 >= 2n+10, (1-R_t) kappa <= lambda_(k,d) <= (1+R_t) binom(k,t) kappa, where kappa is the least nonzero eigenvalue of P_k (P_(V_t) x I) P_k, the inverse square of the cost of symmetrizing V_t x Sym^(k-t) onto J_(k,d)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42205-bosonic-frame
uses: [S43540, S43541, S42200, S0001]
assumes: []
concludes: []
related: [S42205, S42134, S42132, S42202, S42206]
proofs: [attacks/auto-S42205-bosonic-frame/README.md#03-symmetrization-constant]
referees: [attacks/auto-S42205-bosonic-frame/referees.md#03-referee-s43542]
superseded_by:
tags: [polynomial-method, fat-points, spectral, NORM-BASED]
lean:
statement_sha: fc057a99abe50291
---

## Statement

Notation of [[S43540]] and [[S43541]]: $t=d+1$, $J_{k,d}$, $\lambda_{k,d}$, $V_t$, $P_{V_t}$, $R_t$. Let $\kappa_{k,t}$ be the least nonzero eigenvalue of $P_k(P_{V_t}\otimes I^{\otimes(k-t)})P_k$ on $\mathrm{Sym}^k$. If $k>d\ge1$ and $t\ge2n+10$, then:

1. its kernel on $\mathrm{Sym}^k$ is $J_{k,d}^\perp\cap\mathrm{Sym}^k$, and $(1-R_t)\kappa_{k,t}\le\lambda_{k,d}\le(1+R_t)\binom kt\kappa_{k,t}$;
2. $\kappa_{k,t}=\min\{\|(P_{V_t}\otimes I)u\|^2:u\in J_{k,d},\|u\|=1\}$, and $1/\kappa_{k,t}$ is the largest, over unit $u\in J_{k,d}$, of the least $\|v\|^2$ with $v\in V_t\otimes\mathrm{Sym}^{k-t}$ and $P_kv=u$;
3. every unit vector $\phi$ with $\chi(\phi)\le\lfloor(k-1)/d\rfloor$ gives $\kappa_{k,t}\le\|P_{V_t}\phi^{\otimes t}\|^2\le(1-R_t)^{-1}\sum_{s}|\langle s|\phi\rangle|^{2t}$.

Consequently, for fixed $C>3$ and $0<\epsilon<C-3$, with $k=\lceil n^C\rceil$ and $d=\lfloor k/n^{2+\epsilon}\rfloor$ as in [[S42205]], there is $c<\log_2(1/\cos^2\frac\pi8)$ with $\lambda_{k,d}\ge2^{-cn(d+1)}$ for all large $n$ if and only if there is $c<\log_2(1/\cos^2\frac\pi8)$ with $\kappa_{k,d+1}\ge2^{-cn(d+1)}$ for all large $n$. So DD' is equivalent to the second statement for some such $C,\epsilon$.

## Description

What it says. In the DD' regime the fat-point frame is, up to a factor $2^{o(nd)}$, the compression to $\mathrm{Sym}^k$ of a projector, $P_{V_t}\otimes I$. DD' asks that every vector of $J_{k,d}$ keep a fraction $2^{-cn(d+1)}$ of its weight in $V_{d+1}$ on the first $d+1$ tensor factors; equivalently, that every unit vector of $J_{k,d}$ be the symmetrization of some $\sum_ss^{\otimes(d+1)}\otimes w_s$ with $\sum_s\|w_s\|^2\le2^{cn(d+1)}/(1-R_{d+1})$ (the Riesz bound of [[S43541]] converts between the two norms).

Proof. [[S43541]] sandwiches $Q_t$ between multiples of $P_{V_t}$; combine with [[S43540]]. Item 2 is $\kappa=\sigma^+_{\min}(A)^2$ for $A=P_k$ restricted to $V_t\otimes\mathrm{Sym}^{k-t}$, whose range is $J_{k,d}$. Item 3 is the pigeonhole $\phi^{\otimes k}\in J_{k,d}$ of [[S42200]] (as used in [[S42134]]). The equivalence: $\log_2\binom k{d+1}=O(d\log n)=o(nd)$ and $t\ge n^{C-2-\epsilon}\ge2n+10$ for large $n$. NORM-BASED.

Use. Item 3 is the test-vector bound of [[S42134]] without the factor $\binom k{d+1}$; it shows again that DD' needs the fidelity conjecture FLR ([[S42132]]). No lower bound on $\kappa$ is proved: the subspaces $s^t\cdot\mathrm{Sym}^{k-t}$ overlap heavily once $k\ge2t$, so near-orthogonality of the $s^{\otimes t}$ does not pass to the frame.

## Evidence

`attacks/auto-S42205-bosonic-frame/README.md#03-symmetrization-constant`; numbers at $n=1$, $t=12,16$ and $n=2$ in `#04-numerics`.

## History

- 2026-12-02 created by agent E (claim PR 115).
- 2026-12-02 refereed Correct with minor remarks by a fresh referee (`03-referee-S43542.md`): the sandwich of S43541 holds on the full tensor space (sentence added to the proof); the factor $(1-R_t)^{-1}$ restored in the Description.
