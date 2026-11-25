---
id: S41167
aliases: [S41167]
kind: theorem
title: reduction - SRE_gamma (S41166) implies exact S0023 (chi(T^n) >= (n log2(4/3) / C)^(1/gamma))
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S41165]
assumes: [S41166]
concludes: [S0023]
related: [S39565, S39566, S40649, S41168]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [reduction, T-state, gowers-u3, bell-projector, stabilizer-renyi, goal, NORM-BASED, round62]
lean:
statement_sha: e575515c44647bfb
---

## Statement

If [[S41166]] (`SRE_\gamma`) holds with $\gamma\in(0,\frac12)$ and $C>0$, then for every $n\ge1$,
$$\chi(T^{\otimes n})\ \ge\ \Big(\frac{n\log_2(4/3)}C\Big)^{1/\gamma},$$
so exact [[S0023]] holds for every exponent below $1/\gamma$.

## Description

NORM-BASED. One-line direct reduction from the degree-$4$ Bell-projector / Gowers-$U^3$ conjecture [[S41166]] (`SRE_\gamma`) to the exact magic-state goal [[S0023]], requiring neither full-support reduction ([[S2306]]), nor extent multiplicativity, nor `AND_n` ([[S39404]]).

Proof: by [[S41165]](1), $\Psi_2(|T\rangle^{\otimes n})=(3/4)^n$. Applying [[S41166]] to $|f\rangle=|T\rangle^{\otimes n}$ gives $(3/4)^n\ge 2^{-C\chi(T^{\otimes n})^\gamma}$, i.e. $\chi(T^{\otimes n})\ge(n\log_2(4/3)/C)^{1/\gamma}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.6 (Theorem 8).

## History

- 2026-11-25 created in round 62 by line 20.
