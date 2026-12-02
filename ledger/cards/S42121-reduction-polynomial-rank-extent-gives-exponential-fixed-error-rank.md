---
id: S42121
aliases: [S42121]
kind: theorem
title: reduction - polynomial rank-extent (S42120) gives EXT_gamma for every gamma and chi_delta(T^n) >= ((1-delta^2)/A)^(1/C) (4-2 sqrt 2)^(n/C)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S39565-dual-witness
uses: [S0001, S0040, S2301, S4550]
assumes: [S42120]
concludes: [S39565, S41800, S41583]
related: [S41811, S42123]
proofs: [attacks/auto-S39565-dual-witness/01-polynomial-rank-extent.md]
referees: [attacks/auto-S39565-dual-witness/03-referee-S42121-S42123.md, attacks/auto-S39565-dual-witness/04-referee-S42121-S42123.md]
superseded_by:
tags: [extent, rank-extent, T-state, approximate-rank, reduction]
lean:
statement_sha: 32956886e3b97b2b
---

## Statement

Suppose there are constants $A\ge1$ and $C>0$ such that every nonzero vector $|v\rangle$ (on any number of qubits) with $\chi(|v\rangle)\le k$ satisfies $\xi(|v\rangle)\le Ak^C\||v\rangle\|^2$, with $\xi$ as in [[S2301]] (a positive answer to [[S42120]]). Then:
1. for every $\gamma\in(0,\frac12)$ there is $C'$ such that $\xi(|v\rangle)\le2^{C'k^\gamma}\||v\rangle\|^2$ whenever $\chi(|v\rangle)\le k$ (the statement of [[S39565]]);
2. for every $n\ge1$ and $0\le\delta<1$, with $\chi_\delta$ as in [[S0040]],
$$\chi_\delta(T^{\otimes n})\ \ge\ \Big(\frac{1-\delta^2}A\Big)^{1/C}(4-2\sqrt2)^{n/C};$$
3. $\chi_{2^{-2m}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$, with a constant $c'>0$ depending on $A$ and $C$ (the statement of [[S41583]] with $B=2$).

## Description

The argument of [[S41811]] with a polynomial hypothesis. Let $t=\chi_\delta(T^{\otimes n})$, $V$ a span of $t$ stabilizer states with capture at least $1-\delta^2$, and $v=P_VT^{\otimes n}/\|P_VT^{\otimes n}\|$. Then $\chi(v)\le t$, and by [[S4550]] every stabilizer state has squared overlap at most $\cos^{2n}(\pi/8)$ with $T^{\otimes n}$, so $\xi(v)\ge(1-\delta^2)(4-2\sqrt2)^n$. Compare with $At^C$. Part 1 is $\log_2(Ak^C)=O(k^\gamma)$. Part 3 applies part 2 at $\delta=2^{-2m}$ for large $m$ and, for small $m$, uses that one stabilizer state captures at most $\cos^2(\pi/8)<15/16$.

Part 2 at fixed $\delta$ is exponential, so it gives [[S41800]] with any $\epsilon$. It does not by itself give [[S41810]], which needs $C\le16$ ([[S42123]]).

## Evidence

`attacks/auto-S39565-dual-witness/01-polynomial-rank-extent.md`, Lemma 1 and Theorem 2.

## History

- 2026-12-02 proved by agent C (claim S39565).
- 2026-12-02 refereed Correct by a fresh-context referee (`03-referee-S42121-S42123.md`); its cosmetic note: the hypothesis is meant for every $k\ge1$, as in [[S42120]]. An earlier referee run was stopped before it wrote a verdict; its unfinished file was removed.
- 2026-12-02 second independent referee Correct (`04-referee-S42121-S42123.md`).
