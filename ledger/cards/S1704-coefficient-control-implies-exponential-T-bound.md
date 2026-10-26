---
id: S1704
aliases: [S1704]
kind: theorem
title: "coefficient control S1703 at any rate gamma > 0 implies chi(T^m) >= 2^(c m / gamma), so the mass route to S1425 is exponential-strength"
status: refereed
priority: high
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0302, S1420, S1702]
assumes: [S1703]
concludes: [S0023]
related: [S1483, S1700, S1425, S1426, S2301, S2304]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md]
superseded_by: 
tags: [reduction, coefficients, MOD3, obstruction, round30]
lean:
statement_sha: 57affa7e9a34f5ca
---

## Statement

If there are $\gamma>0$ and $C$ such that every $0/1$ vector $f$ has a decomposition $f=\sum_ic_is_i$ into unnormalised stabilizer states with $\sum_i|c_i|2^{-\mathrm{codim}A_i/2}\le C\chi(f)^\gamma$ ([[S1703]]), then $\chi(t^{(n)}_{3,0})\ge\big(\frac{(1-2^{1-n})(\sqrt6-\sqrt2)^n}{3C}\big)^{1/\gamma}$ for all $n$, and there is $c>0$ (depending only on $\gamma$, $C$) with $\chi(T^{\otimes m})\ge2^{cm}$ for all large $m$; in particular [[S0023]] holds.

## Description

Combine the hypothesis with the unconditional mass bound of [[S1702]] at $j=0$, then $\chi(T^{\otimes8(n+2)})\ge\chi(t^{(n)}_{3,0})$ ([[S1420]], upper half) and monotonicity of $\chi(T^{\otimes m})$ in $m$ (projection monotonicity, [[S0302]] Note 0, as in S1420). No Smolensky. The hypothesis is the positive answer to [[S1703]] with $C$ replaced by $2C$ (infimum versus an attaining decomposition). Reading: [[S1483]]'s Description proposes to prove [[S1425]] by finding decompositions with $L\le C\chi^\gamma$, $\gamma<\frac14$; since $L\ge L_\mu$, that statement is at least as strong as an exponential lower bound for $T$, so coefficient control is all-or-nothing, and a proof of [[S1425]] that uses the linear relation only through the size of the coefficients cannot be easier than $\chi(T^{\otimes m})=2^{\Omega(m)}$. The linear relation must enter through the geometry of the pieces, not the size of the coefficients.

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.3, Corollary 1.4.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct after fixes by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 5): the displayed bound from [[S1702]] at $j=0$, the transfer through [[S1420]] and monotonicity re-derived. `uses`: S0303 (not used by the proof) replaced by S0302 (monotonicity in $m$). Statement unchanged. Status set to refereed.
