---
id: S44542
aliases: [S44542]
kind: theorem
title: reduction - ESR (S43620) implies E_2 (S44541), superquadratic approximate rank of T powers at error 2^(-m^2)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S41800-error-ladder
uses: [S0001, S0040]
assumes: [S43620]
concludes: [S44541]
related: [S41800, S43622, S44540]
proofs: [attacks/auto-S41800-error-ladder/README.md#01-ladder]
referees: [attacks/auto-S41800-error-ladder/referees.md#03-referee-s44542]
superseded_by:
tags: [reduction, T-state, approximate-rank, error-ladder]
lean:
statement_sha: bf9ad3cac6dff13f
---

## Statement

If Conjecture ESR ([[S43620]]) holds with constants $\epsilon>0$ and $0<c<\theta=\log_2(1/\cos^2\frac\pi8)$, then $\chi_{2^{-m^2}}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$; in particular Conjecture E$_2$ ([[S44541]]) holds.

## Description

$\chi_\delta$ is non-increasing in $\delta$ ([[S0040]]). For $m\ge2$, $m^2\ge\frac{cm}2+1$ because $c<1$, so $2^{-m^2}\le\delta_m=2^{-cm/2-1}$ and $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$. Proof: `01-ladder.md`, Proposition 3.

With [[S43622]] this puts E$_2$ below the goal: [[S41800]] implies ESR implies E$_2$.

## Evidence

`attacks/auto-S41800-error-ladder/README.md#01-ladder`, Proposition 3.

## History

- 2026-12-03 created in the owner's session (claim S41800, pull request 142; ids S44540 to S44579), status proved.
- 2026-12-03 refereed by a fresh-context referee (`attacks/auto-S41800-error-ladder/referees.md#03-referee-s44542`): Correct, no fixes. Status refereed.
