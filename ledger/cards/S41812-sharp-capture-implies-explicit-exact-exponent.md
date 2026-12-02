---
id: S41812
aliases: [S41812]
kind: theorem
title: Sharp span capture would give an exact exponent of at least 0.2284
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001, S0300]
assumes: [S41673]
concludes: [S41810, S43105]
related: [S41670, S41671, S41800, S41809]
proofs: [attacks/round64-spectral-point/13-adversary.md]
referees: [attacks/auto-S41812-referee/01-referee-S41812.md]
tags: [capture, T-state, exponent, reduction]
statement_sha: 571694a77d0a51bb
---

## Statement

Suppose the answer to [[S41673]] is yes. For $F=\cos^2(\pi/8)$, this asserts $\|P_W T^{\otimes n}\|^2\le F^n\dim W$ for every $n\ge1$ and every stabilizer span $W$. Then
$$
 \chi(T^{\otimes n})\ge F^{-n},\qquad
 c_T\ge\log_2(1/F)=\log_2(4-2\sqrt2)>0.2284.
$$
This would surpass the first benchmark $c_T\ge0.014$ in [[S41810]].

## Description

Let $W$ be the span of an exact decomposition with $r=\chi(T^{\otimes n})$ stabilizer states. Since $T^{\otimes n}$ is a unit vector in $W$, its capture is one. The assumed bound gives $1\le F^n\dim W\le F^n r$. Apply this for every $n$ and take the infimum of $n^{-1}\log_2\chi(T^{\otimes n})$ as in [[S0300]]. The hypothesis concerns arbitrary stabilizer spans. [[S41670]] proves it for subfamilies of a particular product dictionary.

## Evidence

Round 64, Section 6 of `attacks/round64-spectral-point/13-adversary.md`, states the exact-rank consequence immediately after its subadditive capture question. [[S41671]] gives the corresponding implication for approximate rank.

## History

- 2026-11-27 Linked the conditional exact exponent in round 64 to the quantitative goal.
- 2026-12-01 referee (`attacks/auto-S41812-referee/01-referee-S41812.md`): Correct. The three-line argument checked against S0001, S0300 and the Statement of S41673; $\log_2(4-2\sqrt2)=0.22845>0.2284$ recomputed; the conclusion matches both forms of S41810; the consequence $\chi(T^{\otimes n})\ge F^{-n}$ contradicts no known rank. Status set to refereed; `ledger/build.py` not yet re-run.
- 2026-12-02 `concludes` extended to [[S43105]], the successor of [[S41810]] with benchmark $c_T\ge7/100$: the Statement gives $c_T>0.2284$, which is above it. The Statement is unchanged.
