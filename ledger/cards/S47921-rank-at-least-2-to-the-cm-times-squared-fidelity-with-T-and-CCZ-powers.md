---
id: S47921
aliases: [S47921]
kind: theorem
title: "Stabilizer rank at least 2^(cm) times the squared fidelity with T^m (c = 0.003403) or CCZ^m (c = 0.013612), for every m; hence chi_delta >= (1 - delta^2) 2^(cm)"
status: refereed
priority: normal
date: 2026-12-15
round: attacks/auto-S47913-arxiv-rates
uses: [S0001, S0040, S47907, S47919, S47920]
assumes: []
concludes: []
related: [S47913, S47914, S47911, S47912, S47918, S47906, S47909, S47910, S41800, S43620, S4552]
proofs: [attacks/auto-S47913-arxiv-rates/README.md, attacks/auto-S47913-arxiv-rates/manuscript-2026-12-14.tex]
referees: [attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47921, attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47921]
superseded_by:
tags: [T-state, CCZ, approximate-rank, lower-bound, fidelity, exponent, planar-stability, unchecked-import]
statement_sha: 12b51e3978f29fce
---

## Statement

Let $(\psi_m,c)$ be either $(T^{\otimes m},\,0.003403)$, with $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, or $(c_m,\,0.013612)$, with $c_m=(CCZ|{+}{+}{+}\rangle)^{\otimes m}$. For every $m\ge1$ and every nonzero vector $v$ on the qubits of $\psi_m$, the stabilizer rank of $v$ ([[S0001]]) satisfies
$$\chi(v)\ \ge\ 2^{cm}\,\frac{|\langle\psi_m,v\rangle|^2}{\|v\|_2^2}.$$
Consequently, for every $m\ge1$ and every $0\le\delta<1$,
$$\chi_\delta(\psi_m)\ \ge\ (1-\delta^2)\,2^{cm},$$
and for every fixed $0\le\delta<1$, $\chi_\delta(\psi_m)\ge2^{cm}$ for all sufficiently large $m$ ([[S0040]]).

## Description

Theorem 1 of Labib and Russo, *Exponential lower bounds on approximate stabilizer rank from planar tensor stability* (arXiv:2612.22763, 14 December 2026). For $T$ states it improves the rate at fixed error from $1/3000\approx0.000333$ ([[S47913]]) to $0.003403$, about ten times, and it is linear in the squared fidelity, where [[S47913]] needs the fidelity to be at least $2^{-m/3000}$. For CCZ states the earlier cards have an explicit rate only at exponentially small error ([[S47906]]). Like [[S47913]] it implies [[S41800]] and [[S43620]].

Proof. Let $\kappa>0.027225$ be the liminf of [[S47919]]. Normalize $v$, put $R=\chi(v)$ and $F=|\langle\psi_m,v\rangle|^2>0$. Let $j$ run through the multiples of $8$, with $k=mj/8$ for $T$ states and $k=mj/2$ for CCZ states. Then $\chi_{1/2}(c_{2k})\le\chi_{1/2}(\psi_{mj})$, by [[S47907]] for $T$ states and trivially for CCZ states, and $\chi_{1/2}(\psi_{mj})\le\lceil4F^{-j}\rceil R^j$ by [[S47920]]. Dividing logarithms by $j$ and letting $j\to\infty$ gives $\log_2R+\log_2(1/F)\ge\kappa m/8$, respectively $\kappa m/2$, and $0.027225/8=0.003403125$, $0.027225/2=0.0136125$. A vector within $\delta<1$ of $\psi_m$ has squared fidelity at least $1-\delta^2$ with it. The strict margin over $c$ gives the last clause.

What it rests on. The unchecked import [[S47912]], through [[S47918]] and [[S47919]]; the effective status is therefore at most `proved`. The Garcia–Stichtenoth tower [[S47909]] and the error reduction [[S47910]] of the first version are not used.

Context. The manuscript names concurrent work on $T$ states under the same preprint: Lu and Ding (Hexagon 2612.01599v1) with exponent $561/162500\approx0.003452$, slightly larger than $0.003403$, and Liu and Zhou (Hexagon 2612.01733v1) with $1/384$. Neither was read here. The bounds of this theorem are also formalized in Lean 4 in `lean-projector/`, conditional on an interface that packages the planar systems and the comparison inequality; that development was not compared with the notes line by line and is not cited as a proof.

## Evidence

`attacks/auto-S47913-arxiv-rates/README.md`, Section 8. Manuscript, Theorem 1 and Section 5.3. The two divisions are asserted in `attacks/auto-S47913-arxiv-rates/verify_rates.py`, part 1.

## History

- 2026-12-15 carded at the owner's request from the arXiv version. The carded statement is that of the manuscript file in the round directory; the arXiv listing was compared with it for the title, the authors and the two constants.
- 2026-12-15 refereed twice by fresh-context referees, both Correct (`attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47921`, `attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47921`), as an implication from the cited cards. Both checked that [[S47907]] is applied within its range (at $M=2k$, $m=8k$, $\delta=\frac12$), the limit along the subsequence against the liminf, the two divisions, and all three clauses. Remark: the last clause holds from $m\ge8\cdot10^6\log_2\frac1{1-\delta^2}$ for $T$ states and $m\ge2\cdot10^6\log_2\frac1{1-\delta^2}$ for CCZ states. The effective status stays `proved` because [[S47912]] is unrefereed.
