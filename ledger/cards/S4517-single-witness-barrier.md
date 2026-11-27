---
id: S4517
aliases: [S4517]
kind: theorem
title: Single-witness barrier - about 0.64 n^2 random phases are not annihilated by any one phase or stabilizer state
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4510]
assumes: []
concludes: []
related: [S3741, S4518, S2303]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T14.md]
superseded_by:
tags: [full-support, barrier, witness, quadratic-bound, round39]
lean:
statement_sha: dff97bf2dcb7cd31
---

## Statement

Let $\mathcal T$ be a finite family of linear functionals on $\mathbb C^{2^n}$ and $0<p<1$ with $\Pr_\phi[\mu(\phi)\ne0]\ge p$ for each $\mu\in\mathcal T$, where $\phi$ is a uniform phase modulo scalars. Then some list of $\lfloor\ln|\mathcal T|/\ln(1/(1-p))\rfloor+1$ phases is annihilated by no $\mu\in\mathcal T$. For $\mathcal T$ the inner products with all stabilizer states, $p>0.419$ holds, and some list of at most $1.28(\frac{n^2}2+\frac32n+2)+1$ phases has no stabilizer state orthogonal to all of them.

## Description

An argument of the form "any $s$ phases have a common orthogonal stabilizer state not orthogonal to $t$" stops at $0.64n^2+O(n)$, for every target. In general a witness family reaching $s$ needs $\log_2|\mathcal T|\gtrsim s$. So $n^{2+\epsilon}$ by a witness requires a family of size $2^{cn^{2+\epsilon}}$, for instance sums of at least $n^\epsilon$ phases. The test itself is not empty: see S4518.

Proof: union bound. For the value of $p$: restricted to a flat $F$ of dimension $f$, the ratio is a uniform phase on $\mathbb F_2^f$ with uniform symmetric form, and a nonsingular form gives $|\mathbb E\theta|^2=2^{-f}\ne0$. The nonsingular fraction is $\prod_{i\text{ odd},i\le f}(1-2^{-i})$. There are at most $2.4\cdot2^{n+n(n+1)/2}$ stabilizer states.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Theorem 5.1. Two counts are quoted from the literature: invertible symmetric matrices over $\mathbb F_2$ (MacWilliams, Amer. Math. Monthly 76, 1969) and stabilizer states (Aaronson-Gottesman 2004).

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T14.md`): Minor. Union bound, uniform form on flats, nonsingular fraction, $p_\infty$, state count and 1.28 all recomputed. The random tuple may repeat; padding gives exactly $N$ distinct phases unless $N$ exceeds the number of phases. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
