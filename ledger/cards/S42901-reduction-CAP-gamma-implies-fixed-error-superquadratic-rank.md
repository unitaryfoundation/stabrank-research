---
id: S42901
aliases: [S42901]
kind: theorem
title: reduction - CAP_gamma (S42900) implies S41800, chi_delta(T^m) >= m^(2+eps) for every delta < 1 and eps < 1/gamma - 2
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-merge-bound
uses: [S41671]
assumes: [S42900]
concludes: [S41800]
related: [S41811, S42217, S41673]
proofs: [attacks/auto-S41673-merge-bound/README.md#01-merge-bound]
referees: [attacks/auto-S41673-merge-bound/referees.md#02-referee-s42901-s42902]
superseded_by:
tags: [reduction, capture, approximate-rank, T-state]
lean:
statement_sha: 9a190f81e818b92e
---

## Statement

If Conjecture CAP_gamma ([[S42900]]) holds with constants $\gamma<\frac12$ and $C$, then for every $0<\delta<1$ and every $0<\epsilon<\frac1\gamma-2$, $\chi_\delta(T^{\otimes m})\ge m^{2+\epsilon}$ for all sufficiently large $m$; in particular [[S41800]] holds.

## Description

Put $L=m\log_2(1/F)$. A stabilizer span $W$ of dimension $d$ with $Cd^\gamma\le L/2$ captures at most $2^{-L/2}$, so $\dim W/\mathrm{cap}_W\ge2^{L/2}$. Any other span has $\dim W/\mathrm{cap}_W\ge d>(L/2C)^{1/\gamma}$. So $\varrho_m\ge(L/2C)^{1/\gamma}$ for large $m$, and [[S41671]] gives $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)\varrho_m$. Proof: `attacks/auto-S41673-merge-bound/README.md#01-merge-bound`, Proposition 2.

The case $\gamma\le0$: the hypothesis forces $C>0$ (for $n=1$ and $W=\mathbb C^2$, $f^*(2)\ge1/F>1$), so CAP_gamma with $\gamma\le0$ implies CAP_gamma' with the same $C$ for every $\gamma'\in(0,\frac12)$. The clause "for every $0<\epsilon<\frac1\gamma-2$" is then read with $\gamma$ replaced by any such $\gamma'$, and "in particular [[S41800]]" holds for every $\gamma<\frac12$.

## Evidence

Proof file, Section 4.

## History

- 2026-12-02 created by agent D (claim PR #87, ids S42900-S42939).
- 2026-12-02 refereed: fresh-context referee, Correct with minor fixes (the case $\gamma\le0$ reduced to $\gamma>0$ in the Description; $\epsilon>0$ added in the proof file); `attacks/auto-S41673-merge-bound/referees.md#02-referee-s42901-s42902`.
