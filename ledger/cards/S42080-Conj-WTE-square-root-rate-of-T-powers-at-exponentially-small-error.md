---
id: S42080
aliases: [S42080]
kind: conjecture
title: Conj WTE - square-root rate at exponentially small error - chi_(2^(-Ak))(T^k) >= 2^(C sqrt k) with C > 2 sqrt(2 A log2 15)
status: deprecated
priority: normal
date: 2026-12-02
round: attacks/auto-S41583-oai26-price-robustness
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41583, S41581, S41584, S41800, S42081, S42082, S42083, S47914]
proofs: []
referees: []
superseded_by: S47914
tags: [T-state, lower-bound, approximate-rank, error-reduction, auto-S41583]
lean:
statement_sha: de9db467e9e6596c
---

## Statement

There are constants $A>0$ and $C>2\sqrt{2A\log_215}$ such that $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{C\sqrt k}$ for all sufficiently large $k$.

## Description

A weak form of TE ([[S41583]]): at error $2^{-Ak}$ it asks for rank $2^{C\sqrt k}$ instead of $2^{c'k}$. TE implies it ([[S42083]]), and it implies the fixed-error goal [[S41800]] ([[S42081]]). The threshold $2\sqrt{2A\log_215}\approx5.59\sqrt A$ comes from the error reduction [[S41581]]: $\ell$ levels of 15-to-1 distillation buy error $15^{-\ell^2/2}$ at a factor $15^\ell$ in the number of qubits, so error $2^{-Ak}$ on $k$ qubits corresponds to constant error on $n\approx2^{\sqrt{2A\log_215\,k}}$ qubits, and rank $2^{C\sqrt k}$ there is $n^{C/\sqrt{2A\log_215}}$.

The scale is right. By [[S42082]], if $\chi_\delta(T^{\otimes n})\le n^{2+o(1)}$ at one $\delta\le\frac14$, then $\chi_{2^{-Ak}}(T^{\otimes k})\le2^{(2\sqrt{2A\log_215}+o(1))\sqrt k}$ for every $A$. So WTE sits between S41800 ($\beta^->2$) and its weakest form ($\beta^+>2$), rescaled to exponentially small error.

What is known: nothing above polynomial. The robust bounds of order $k^2/\log k$ ([[S2305]], [[S4552]]) are polynomial, and exactness with integrality ([[S41579]], [[S41585]]) certifies at most rank of order $k/\log k$ at error $2^{-Ak}$.

## Evidence

`attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md`.

## History

- 2026-12-02 created by agent B (claim on S41583, pull request 18).
- 2026-12-14 settled: true. TE ([[S41583]]) is settled by [[S47914]], and TE implies this card by [[S42083]] (refereed). S47914 rests on the import [[S47912]] from the preprint *Arithmetic tensor geometry*, whose proof is unchecked here. Closed with [[S41800]] at the owner's request. A reduction assumes this card ([[S42081]]), so it stays a conjecture card for the builder and, as for [[S41810]], is closed as `deprecated` with `superseded_by: S47914`: it is settled, not withdrawn.
