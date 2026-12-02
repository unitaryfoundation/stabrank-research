---
id: S42207
aliases: [S42207]
kind: conjecture
title: Conj DD-qp - for some k at most exp(C' ln^2 m) and k/d at least m^gamma, the k-th power of T^m is at distance at least exp(-c ln^2 m) from J_(k,d), with c + C'/2 < (gamma-2)(gamma+2)/(8 ln 15)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-dd-witnesses
uses: [S0001, S42200]
assumes: []
concludes: []
related: [S42202, S42208, S41800]
proofs: []
referees: []
superseded_by:
tags: [T-state, approximate-rank, polynomial-method, fat-points, open]
lean:
statement_sha: 182a7729f4216245
---

## Statement

There are real constants $\gamma>2$ and $c,C'\ge0$ with
$$c+\tfrac{C'}2\ <\ \frac{(\gamma-2)(\gamma+2)}{8\ln15}$$
such that for all sufficiently large $m$ there are integers $k>d\ge1$ with $k\le e^{C'(\ln m)^2}$, $k/d\ge m^\gamma$ and, with $J_{k,d}$ as in [[S42200]],
$$\mathrm{dist}\big((T^{\otimes m})^{\otimes k},\ J_{k,d}\big)\ \ge\ e^{-c(\ln m)^2}.$$

## Description

What it says. A weakening of Conjecture DD ([[S42202]]): the distance may be quasi-polynomially small and $k$ quasi-polynomially large, provided the constants stay below the threshold. DD with constants $(C,\epsilon,\ell)$ implies DD-qp with $\gamma=2+\epsilon$ and any $c,C'>0$ small enough, since $k=\lceil m^C\rceil\le e^{C'(\ln m)^2}$ and $m^{-\ell}\ge e^{-c(\ln m)^2}$ for large $m$.

Why it matters. DD-qp implies the goal [[S41800]] ([[S42208]]). The threshold is exactly what the error reduction [[S41581]] can absorb at growing depth $\ell\approx b\ln m/\ln15$, $b<(\gamma-2)/2$; on this route a distance $e^{-\omega((\ln m)^2)}$ at fixed $\gamma$ cannot be used (`01-witnesses.md`, 1.4). For $\gamma=2+\epsilon$ and polynomial $k$ the condition reads $c<\epsilon(1+\epsilon/4)/(2\ln15)$.

## Evidence

`attacks/auto-S42202-dd-witnesses/01-witnesses.md`, Section 1.

## History

- 2026-12-02 stated by agent E (pull request 24).
- 2026-12-02 checked by two fresh-context referees (`02-referee-A.md`, `03-referee-B.md`): well posed, and DD implies DD-qp as the Description says (recorded as [[S42213]]).
