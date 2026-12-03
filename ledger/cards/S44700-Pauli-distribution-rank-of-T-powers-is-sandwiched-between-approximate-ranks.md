---
id: S44700
aliases: [S44700]
kind: theorem
title: Pauli-distribution rank of T powers is sandwiched between approximate ranks - chi_(sqrt(152 t))(T^n) <= chi^Xi_t(T^n) <= chi_(t/sqrt2)(T^n), uniformly in n
status: proved
priority: normal
date: 2026-12-03
round: attacks/auto-S42232-pdr-equivalence
uses: [S0040, S42231, S43942]
assumes: []
concludes: []
related: [S42232, S42233, S42234, S41800]
proofs: [attacks/auto-S42232-pdr-equivalence/01-pdr-equivalence.md]
referees: []
superseded_by:
tags: [pauli-spectrum, approximate-rank, T-state, fidelity]
lean:
statement_sha: 96443a20f85733d5
---

## Statement

With $\chi_\delta$ as in [[S0040]] and $\chi^\Xi_t$ as in [[S42231]], for every $n\ge1$ and every $t\ge0$,
$$\chi^\Xi_t(T^{\otimes n})\le\chi_{t/\sqrt2}(T^{\otimes n}),$$
and if moreover $t<\frac1{152}$, then
$$\chi_{\sqrt{152t}}(T^{\otimes n})\le\chi^\Xi_t(T^{\otimes n}).$$

## Description

The upper bound is [[S42231]](1). The lower bound combines uniform Pauli-distribution stability ([[S43942]], constant 152) with the Pauli invariance of capture:
- a unit vector $f$ whose Pauli distribution is within $t$ of that of $T^{\otimes n}$ has fidelity at least $1-152t$ with some Pauli image $QT^{\otimes n}$;
- so the span of the $\chi(f)$ stabilizer states in an optimal decomposition of $f$ captures $1-152t$ of $QT^{\otimes n}$, hence of $T^{\otimes n}$.

The upper bound needs no restriction on $t$. The lower bound needs $\sqrt{152t}<1$.

So the Pauli-distribution rank at total variation $t$ equals the approximate rank at some error between $t/\sqrt2$ and $\sqrt{152t}$. An argument that sees an approximant only through its Pauli distribution is worth exactly a fixed-error bound. [[S43942]]'s Description records the lower bound in prose; this card states it with both sides.

## Evidence

Proof file: `attacks/auto-S42232-pdr-equivalence/01-pdr-equivalence.md`, Theorem A.

## History

- 2026-12-03 proved by agent C (claim S42232, PR 146, ids S44700-S44739).
