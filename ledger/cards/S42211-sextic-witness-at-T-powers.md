---
id: S42211
aliases: [S42211]
kind: proposition
title: the six-copy sextic is a constant-value witness at T^n - dist((T^n)^(6), J_(6,5)) >= (1/2) sqrt(2 - 2 (5/8)^n)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-dd-witnesses
uses: [S0001, S42200, S42201]
assumes: []
concludes: []
related: [S42202]
proofs: [attacks/auto-S42202-dd-witnesses/01-witnesses.md]
referees: [attacks/auto-S42202-dd-witnesses/02-referee-A.md, attacks/auto-S42202-dd-witnesses/03-referee-B.md]
superseded_by:
tags: [T-state, polynomial-method, fat-points, stabilizer-testing]
lean:
statement_sha: 9bab2bd74a3f19d1
---

## Statement

Let $t=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $n\ge1$, and $R=R(O)$ as in [[S42201]]. Then $\langle t^{\otimes6}|r(O)|t^{\otimes6}\rangle=5/8$ for the one-qubit operator $r(O)$, and, with $J_{6,5}$ as in [[S42200]],
$$\mathrm{dist}\big((t^{\otimes n})^{\otimes6},\ J_{6,5}\big)\ \ge\ \tfrac12\sqrt{2-2(5/8)^n}.$$

## Description

What it says. Stabilizer testing (Gross, Nezami, Walter) in the language of [[S42200]]: the sextic $g(x)=\langle\phi|(R-I)|x^{\otimes6}\rangle$ with $\phi=(R-I)(t^{\otimes n})^{\otimes6}$ vanishes on stabilizer states, so it lies in $J_{6,5}^\perp$, and its value at $T^{\otimes n}$ is bounded below by a constant. It certifies only ratio $6/5$ (so $\chi_\delta\ge2$); recorded as the only explicit witness at $T^{\otimes n}$ with value bounded below, and as a test case for Conjecture DD ([[S42202]]).

Proof (`01-witnesses.md`, 3.4). $\langle t^{\otimes6}|r(O)|t^{\otimes6}\rangle=2^{-6}\sum_{x\in\mathbb F_2^6}\zeta^{|x|-|Ox|}$, $\zeta=e^{i\pi/4}$: even $x$ give $32$; odd $x$ have $|Ox|=6-|x|$ and give $-6+20-6=8$; total $40/64$. So $\|\phi\|^2=2-2(5/8)^n$, $g(T^{\otimes n})=\|\phi\|^2$, the tensor of $g$ is $P_{\mathrm{sym}}(R-I)\phi$ of norm at most $2\|\phi\|$, and distance equals the maximal value $|f(\psi)|/\|f\|$ over $f\in J^\perp$.

## Evidence

`attacks/auto-S42202-dd-witnesses/01-witnesses.md`, Section 3.

## History

- 2026-12-02 created by agent E (pull request 24).
- 2026-12-02 refereed: Correct by two fresh-context referees (`02-referee-A.md`, `03-referee-B.md`). Referee B: at $n=1$ the bound is an equality, the exact distance being $\sqrt3/4$.
