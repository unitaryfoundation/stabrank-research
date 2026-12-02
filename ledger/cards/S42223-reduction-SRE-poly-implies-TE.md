---
id: S42223
aliases: [S42223]
kind: theorem
title: reduction - a positive answer to S42221 (Psi_2 polynomial in the rank) gives TE (S41583) with B = 2
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S42221-sre-poly-te
uses: [S0001, S0040, S4550, S41400, S42222]
assumes: [S42221]
concludes: [S41583]
related: [S41584, S42121, S41800]
proofs: [attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te]
referees: [attacks/auto-S42221-sre-poly-te/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, approximate-rank, T-state, reduction]
lean:
statement_sha: a54f76d01dae22a8
---

## Statement

Suppose $A\ge1$ and $C>0$ satisfy $\Psi_2(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-C}$ for every $n\ge1$ and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$ (a positive answer to [[S42221]]). Put $\lambda=\log_2\frac43$, $m_0=\lceil2\log_2(13A)/\lambda\rceil$ and $c'=\min(\frac\lambda{2C},\frac1{m_0})$. Then $\chi_{2^{-2m}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$, so [[S41583]] holds with $B=2$.

## Description

A span capturing $T^{\otimes m}$ up to error $\epsilon=2^{-2m}$ contains the unit vector $v=P_VT^{\otimes m}/\|P_VT^{\otimes m}\|$, at distance at most $\sqrt2\epsilon$ from $T^{\otimes m}$. By [[S42222]], $\Psi_2(v)\le(3/4)^m+8\sqrt2\cdot4^{-m}<13\cdot2^{-\lambda m}$, so the hypothesis forces $\chi(v)\ge(13A)^{-1/C}2^{\lambda m/C}$. Small $m$ are covered by $\chi_\epsilon\ge2$, since one stabilizer state captures at most $\cos^{2m}\frac\pi8<\frac{15}{16}$ ([[S4550]]).

With [[S41584]] it gives $\chi_\delta(T^{\otimes n})\ge n^K$ for every $\delta\le\frac14$, every $K$ and all large $n$: [[S41800]] with every exponent.

## Evidence

`attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te`, Theorem 2.

## History

- 2026-12-02 proved by agent E (claim S42221, PR 82).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`); the referee also checked the small-$m$ fact $F(T^{\otimes m})\le\cos^2\frac\pi8$ from first principles.
