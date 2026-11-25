---
id: S40649
aliases: [S40649]
kind: theorem
title: reduction - FID_fs_gamma (S40648) implies both exact S0023 (superquadratic chi(T^n)) and QUP_gamma / AND_(2+eps) (S39404)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2305, S2306, S39400, S39401]
assumes: [S40648]
concludes: [S0023, S39404]
related: [S39565, S39566, S40650]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: [attacks/round62-dicke-beyond-32-25/10-referee-07.md]
superseded_by:
tags: [reduction, fidelity, T-state, AND, uncertainty-principle, goal, NORM-BASED, round62]
lean:
statement_sha: cb8da72fb69b1b39
---

## Statement

If [[S40648]] (FID$^{\mathrm{fs}}_\gamma$) holds with $\gamma\in(0,\frac12)$ and $C>0$, then:

1. For every $n\ge1$, $\chi(T^{\otimes n})\ge\frac12\bigl(\frac{n\log_2(4-2\sqrt2)}{C}\bigr)^{1/\gamma}+\frac12$, so exact [[S0023]] holds for every exponent below $1/\gamma$.
2. For every $n$, every affine subspace $D\subseteq\mathbb F_2^n$, and every nonzero $g:D\to\mathbb C$, $\mathrm{def}_D(g)\le(C+1)\,\mathrm{ph}_D(g)^\gamma$, so [[S39404]] (QUP$_\gamma$ / superquadratic AND) holds with exponent $\gamma$.

## Description

NORM-BASED. Connects the full-support fidelity conjecture [[S40648]] in a single hop to both the exact magic-state goal [[S0023]] and the quadratic uncertainty / AND conjecture [[S39404]].

Proof: (1) Let $k=\chi(T^{\otimes n})$. By [[S2306]](1), some $F\in\mathrm{Cliff}_n$ maps $T^{\otimes n}$ into the span of $r\le2k-1$ full-support phases. By Clifford invariance and multiplicativity of $F_S$ on $T^{\otimes n}$ ([[S2305]], [BBC+19, Prop. 1]), $(4-2\sqrt2)^{-n}=F_S(F|T\rangle^{\otimes n})\ge F_{\mathrm{fs}}(F|T\rangle^{\otimes n})\ge2^{-C(2k-1)^\gamma}$. (2) For $|0^\ell\rangle$ with $\mathrm{fs}(|0^\ell\rangle)=s$, every normalized full-support phase has $|\langle\psi|0^\ell\rangle|^2=2^{-\ell}$, so $F_{\mathrm{fs}}(|0^\ell\rangle)=2^{-\ell}\ge2^{-Cs^\gamma}$, giving $A(s)\le Cs^\gamma$ and hence $\mathrm{def}_D(g)\le U(s)\le A(s)+1\le(C+1)s^\gamma$ by [[S39401]].

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.7 (Theorem 10).

## History

- 2026-11-25 created in round 62 by line 07.
