---
id: S47925
aliases: [S47925]
kind: theorem
title: "Fixed-error lower exponents 0.008519 for T and 0.027226 for CCZ, with rank at least 2^(cm) times squared fidelity at every length"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47923, S47924]
assumes: []
concludes: []
related: [S47912, S47919, S47921, S47914, S43105]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, CCZ, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 24dc2da1cee3adcc
---

## Statement

Let $(\psi_m,c)$ be either $(T^{\otimes m},0.008519)$, with $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, or $((CCZ|+++\rangle)^{\otimes m},0.027226)$. For every $m\ge1$ and every nonzero vector $v$ on the qubits of $\psi_m$,
$$
 \chi(v)\ge 2^{cm}\frac{|\langle\psi_m,v\rangle|^2}{\|v\|_2^2}.
$$
Consequently $\chi_\delta(\psi_m)\ge (1-\delta^2)2^{cm}$ for every $m\ge1$ and $0\le\delta<1$, and $\chi_\delta(\psi_m)\ge2^{cm}$ for all sufficiently large $m$ at each fixed $0\le\delta<1$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. This strengthens the fixed-error estimates of [[S47921]] and the T exponent $561/162500$ of Lu and Ding. The argument uses the same unchecked planar input [[S47912]], through [[S47923]]. The bound in [[S43103]] remains stronger at zero error.

Apply [[S47922]] and [[S47923]] with $N=2k\chi_{1/2}(\psi_m)$. For $m=3k$ in the T case use [[S47924]], and for $m=k$ in the CCZ case take a random binary code. The strict transport margins allow a fixed $\gamma$ between the threshold in [[S47923]] and $I_*-\rho$. The resulting liminf bounds along these lengths are $7888789/925979200$ and $53603867/1968844800$, respectively. Clifford averaging ([[S47920]]) transfers them to the fidelity bounds at every length.

## Evidence

Sections 5–7 of the proof. The verifier checks the strict inequalities and both exact fractions. The proof links to the prior fixed-error results.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
