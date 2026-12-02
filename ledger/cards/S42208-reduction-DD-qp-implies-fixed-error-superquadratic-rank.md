---
id: S42208
aliases: [S42208]
kind: theorem
title: reduction - Conjecture DD-qp (S42207) implies S41800, via the directional-degree certificate and error reduction at depth growing like log m
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-dd-witnesses
uses: [S0001, S0040, S42200, S41581, S41577]
assumes: [S42207]
concludes: [S41800]
related: [S42203, S42202]
proofs: [attacks/auto-S42202-dd-witnesses/01-witnesses.md]
referees: [attacks/auto-S42202-dd-witnesses/02-referee-A.md, attacks/auto-S42202-dd-witnesses/03-referee-B.md]
superseded_by:
tags: [reduction, T-state, approximate-rank, polynomial-method]
lean:
statement_sha: c040ed9b0e7eb2ca
---

## Statement

If Conjecture DD-qp ([[S42207]]) holds with constants $\gamma,c,C'$, then there is $\epsilon'>0$ with $\chi_{1/4}(T^{\otimes M})\ge M^{2+\epsilon'}$ for all sufficiently large $M$. In particular DD-qp implies [[S41800]].

## Description

Proof (`01-witnesses.md`, Proposition 1.3). Put $\beta=(\gamma-2)/2$, so $\beta(1+\beta/2)=(\gamma-2)(\gamma+2)/8$; $c_1=c+C'/2$; $L=\ln m$. Choose $b\in(0,\beta)$ with $(b+b^2/2)/\ln15>c_1$, $\ell(m)=\lceil bL/\ln15\rceil$, $n(m)=15^{\ell(m)}m\le15m^{1+b}$. (i) With $\delta'=\frac12e^{-c_1L^2}$, $\sqrt k\,\delta'\le\frac12e^{-cL^2}<\mathrm{dist}$, so [[S42200]] gives $\chi_{\delta'}(T^{\otimes m})\ge m^\gamma$. (ii) [[S41581]] at $\delta=\frac14$: $\ln\delta_\ell=\ln\frac74+\frac\ell2\ln\frac{56}{15}-\frac{\ell^2}2\ln15-\ell L<\ln\delta'$ for large $m$, so $\chi_{1/4}(T^{\otimes n(m)})\ge\frac12m^\gamma\ge\frac12(n(m)/15)^{\gamma/(1+b)}$ with $\gamma/(1+b)>2$. (iii) $n(m+1)\le30\,n(m)$ and [[S41577]] (monotonicity in the number of qubits) fill in every $M$.

Relation to [[S42203]]. Same chain with depth growing in $m$ instead of fixed; it shows the hypothesis of [[S42203]] can be weakened from polynomially small to $e^{-c(\ln m)^2}$ distance, with $c$ below the stated threshold.

## Evidence

`attacks/auto-S42202-dd-witnesses/01-witnesses.md`, Section 1.

## History

- 2026-12-02 created by agent E (pull request 24).
- 2026-12-02 refereed: Correct by two independent fresh-context referees (`02-referee-A.md`, `03-referee-B.md`), each recomputing $\delta_\ell$ from the Statement of [[S41581]], the ceiling in $\ell(m)$ and the interpolation $n(m+1)\le30n(m)$ (for large $m$). Two referees because it concludes a goal.
