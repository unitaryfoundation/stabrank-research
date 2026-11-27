---
id: S41581
aliases: [S41581]
kind: theorem
title: error reduction for T powers - chi_(delta_l)(T^m) <= 2 chi_delta(T^(15^l m)) with delta_l = O(delta n^(-l)), so constant delta and delta = n^(-C) have the same polynomial exponent
status: refereed
priority: high
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040, S41577, S41580]
related: [S0023, S4233, S4552, S2305, S41582, S41583]
proofs: [attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md]
referees: [attacks/round64-spectral-point/30-referee-error-reduction.md]
superseded_by:
tags: [T-state, approximate-rank, distillation, error-reduction, lower-bound, round64]
lean:
statement_sha: 95f83e2a5df3b4c6
---

## Statement

Let $m,\ell\ge1$, $n=15^\ell m$ and $0<\delta\le\frac14$. Then
$$\chi_{\delta_\ell}(T^{\otimes m})\ \le\ 2\,\chi_\delta(T^{\otimes n}),\qquad\delta_\ell=7\delta\cdot\frac{56^{\ell/2}\,15^{\ell(\ell-1)/2}}{n^\ell}.$$
Consequently, for every $C>0$ there is $\ell$ (any $\ell>C$) such that for all large $n$ divisible by $15^\ell$: $\chi_\delta(T^{\otimes n})\ge\frac12\chi_{n^{-C}}(T^{\otimes n/15^\ell})$.

## Description

Proof. Take $v$ of rank $\chi_\delta(T^{\otimes n})$ within $\delta$ of $T^{\otimes n}$ and apply [[S41580]] $\ell$ times, with the conjugate maps at even levels. The off-plane norm is multiplied by $\sqrt{56}/n_j$ at level $j$, $n_j=n/15^j$; the in-plane coefficients $(a,b)$ of $T^{\otimes\cdot}$ and $(ZT)^{\otimes\cdot}$ move by at most $15\delta/n$ in total, so $|a|-|b|\ge1-\sqrt2\delta-30\delta/n\ge\frac17$. If $w=a\,t+bQt+\rho$ with $Q=Z^{\otimes m}$, then $(a-bQ)w/(a^2-b^2)$ has at most twice the rank and is within $\|\rho\|/(|a|-|b|)$ of $t$. Complex conjugation preserves $\chi_\epsilon$.

What it says. For T-powers the approximate rank at constant error and at inverse-polynomial error are the same up to a factor 2 and a constant factor in the number of qubits. With $\ell=\epsilon\log_{15}n$ levels the error is $n^{-\Theta(\epsilon\log n)}$ on $n^{1-\epsilon}$ qubits. Some bound on $\delta$ is needed: $\mathrm{cat}_n$ is at distance $1/\sqrt2$ from $T^{\otimes n}$.

Consequences.

- The approximate form of [[S0023]] at constant $\delta$ is equivalent to $\chi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$ for some fixed $C$.
- Transfers that only work at $\delta=n^{-C}$ now reach constant $\delta$: [[S41582]].
- An exponential bound at exponentially small error suffices for every polynomial: [[S41583]], [[S41584]].
- Contrapositive: if $\chi_\delta(T^{\otimes n})\le n^\beta$ at a constant $\delta$, then $T^{\otimes k}$ has approximants of rank $2^{O(\beta\sqrt k)}$ with $\ell_2$ error $2^{-1.9k}$ (take $\ell\approx\sqrt k$), that is, agreeing with $\zeta^{|x|}$ to relative accuracy $2^{-1.4k}$ at every point.

It does not by itself improve any lower bound: the known robust bounds ([[S4552]], [[S2305]]) do not depend on $\delta$.

## Evidence

`attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`, Theorem 2.2 and Section 3.

## History

- 2026-11-26 created. Novelty unchecked.
- 2026-11-26 round 64 referee (`attacks/round64-spectral-point/30-referee-error-reduction.md`, claim C3): Correct. Drift of the in-plane coefficients below $14.94\,\delta/n$, $|a|-|b|\ge0.1464\ge\frac17$, formula for $\delta_\ell$ right, conjugate maps at even levels well defined; the plane fix uses $\|(a+bQ)^{-1}\|=1/\min|a\pm b|$. The hypothesis $\delta\le\frac14$ is not needed: the proof works whenever $1-\sqrt2\delta-30\delta/n>0$, so for every fixed $\delta<1/\sqrt2$ and large $n$, with that quantity inverted in place of 7. The consequence stated for TE also uses monotonicity in the number of qubits ([[S41577]]).
