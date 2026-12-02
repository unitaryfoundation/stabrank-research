---
id: S42053
aliases: [S42053]
kind: computation
title: two copies of (|0>+lambda|1>) need at least four T states for every lambda outside the 5 stabilizer and 12 T-type values; single-copy census for up to three T states
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42050-two-copy-rates
uses: [S0001, S42047, S42052]
related: [S42050, S42049, S42051]
proofs: [attacks/auto-S42050-two-copy-rates/README.md#01-two-copy, attacks/auto-S42050-two-copy-rates/power_outputs.py]
referees: [attacks/auto-S42050-two-copy-rates/referees.md#02-referee-s42053]
superseded_by:
tags: [T-state, T-count, lower-bound]
lean:
statement_sha: 42ec6ddb429fa3e4
---

## Statement

With stabilizer maps, $P_\lambda=|0\rangle+\lambda|1\rangle$ and $m_l(\lambda)$ as in [[S42047]], $\omega=e^{i\pi/4}$, let $\mathcal S_{17}=\{0,\pm1,\pm i\}\cup\{\omega^{\pm1},\omega^{\pm3},\pm(\sqrt2\pm1),\pm i(\sqrt2\pm1)\}$.

1. $m_2(\lambda)\ge4$ for every $\lambda\in\mathbb C\setminus\mathcal S_{17}$.
2. $m_1(\lambda)\le1$ if and only if $\lambda\in\mathcal S_{17}$. Exactly $48$ values $\lambda$ have $m_1(\lambda)=2$, namely $i^s\mu$ ($s=0,1,2,3$) for $\mu\in\{3\pm2\sqrt2,\ 2^{1/2},\ 2^{-1/2},\ (1\pm i)(1\pm2^{-1/2}),\ \sqrt2\pm i,\ (\sqrt2\pm i)/3,\ (2\sqrt2\pm i)/3\}$ (all sign choices independent), and exactly $336$ further values have $m_1(\lambda)=3$.
3. $m_2(\lambda)=4$ for each of the $48$ values with $m_1(\lambda)=2$.

## Description

What it says. The cheapest way to make two copies of $P_\lambda$, for any $\lambda$ that is not stabilizer or a Clifford image of $T$, uses at least as many $T$ states as making the copies one at a time from the cheapest single-copy values. No amortisation happens at block length 2 with at most three $T$ states.

How. Every stabilizer map from $m$ to $l$ qubits is a contraction with a stabilizer state on $m+l$ qubits and every stabilizer state gives one (postselected teleportation), so the images of $|T\rangle^{\otimes m}$ are $\sum_x\omega^{-|x|}\Psi(x,y)$ over the $2^n\prod_{j\le n}(2^j+1)$ stabilizer states $\Psi$, $n=m+l$, listed once each in a canonical form (affine support in reduced row echelon form, phase $i^{\ell\cdot u}(-1)^{q(u)}$). `power_outputs.py m l` runs over all of them, checks the count, and lists every $\lambda$ with an output proportional to $P_\lambda^{\otimes l}$; an algebraic-integer separation argument shows the floating-point test can neither miss a solution nor misclassify one. Runs $(m,l)=(1,1),(2,1),(3,1),(2,2),(3,2)$ (60 to 2,423,520 states).

Meaning. By Corollary 5.2 of the proof file, any $\lambda\notin\mathcal S_{17}$ with amortised rate $r(\lambda)<2$, as [[S42050]] needs by the hundreds ([[S42049]]), must use blocks of length at least 3; the next decisive case, $m_3(\lambda)\le4$, needs the $8.1\cdot10^{10}$ seven-qubit stabilizer states. Part 1 is evidence against [[S42050]] at the shortest block length, not a refutation.

Does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S42050-two-copy-rates/README.md#01-two-copy` (Lemma 1.1, Lemma 2.1, Section 3, Proposition 5.1, Corollary 5.2) and the runs of `attacks/auto-S42050-two-copy-rates/power_outputs.py` listed there.

## History

- 2026-12-02 created by agent A (claim PR #70, ids S42053-S42079).
- 2026-12-02 fresh-context referee (`attacks/auto-S42050-two-copy-rates/referees.md#02-referee-s42053`): Correct with minor fixes (key de-duplication for the counts in part 2, scalar wording in Lemma 1.1, inputs of Corollary 5.2(a)). Fixes applied (script merges keys within $10^{-6}$; re-runs at $(2,1)$, $(3,1)$ unchanged: 65 and 401 values); re-check by the same referee: Correct. Status refereed.
