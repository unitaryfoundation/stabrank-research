---
id: S40889
aliases: [S40889]
kind: theorem
title: reduction - FID_lin_gamma (S40888) implies both FID_fs_gamma (S40648, hence exact S0023 and S39404) and E-AND_A (S39784) with A = 1/gamma
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2322, S39561, S42129]
assumes: [S40888]
concludes: [S40648, S39784]
related: [S0023, S39404, S40649]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: [attacks/round62-dicke-beyond-32-25/16-referee-13.md]
superseded_by:
tags: [reduction, fidelity, AND, support-dimension, T-state, NORM-BASED, round62]
lean:
statement_sha: da2ce59c1de245e9
---

## Statement

If [[S40888]] (FID$^{\mathrm{lin}}_\gamma$) holds with $\gamma\in(0,\frac12)$ and $C>0$, then:

1. [[S40648]] (FID$^{\mathrm{fs}}_\gamma$) holds with the same $(\gamma,C)$ (hence exact [[S0023]] and [[S39404]] follow via [[S40649]]); and
2. [[S39784]] (E-AND$_A$) holds with $A=1/\gamma>2$: there exists $c_0>0$ such that $E_\infty(d)\ge c_0d^{1/\gamma}$ for all $d\ge1$.

## Description

NORM-BASED. Wires [[S40888]] (FID$^{\mathrm{lin}}_\gamma$) cleanly into both [[S40648]] (which reaches exact [[S0023]] and [[S39404]] via [[S40649]]) and [[S39784]] (E-AND$_A$, the stronger support-dimension form of AND driving the twist-free slice transfer [[S39783]]).

Proof: (1) Immediate from $F_{\mathrm{fs}}(f)\ge F_{\mathrm{lin}}(\Phi;f)\ge2^{-Cs^\gamma}$. (2) For $s=E_\infty(d)$, [[S40886]](3)(a) (via [[S2322]]) gives $r\le2s-1$ full-support phases $\widetilde\Phi$ spanning $1$ with $F_{\mathrm{lin}}(\widetilde\Phi;1)\le2^{-(d-\log_2(2s))}$. By [[S40888]], $d\le C(2s)^\gamma+\log_2(2s)\le(2^\gamma C+C_1(\gamma))s^\gamma$, giving $E_\infty(d)\ge c_0d^{1/\gamma}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.7 (Theorem 9).

## History

- 2026-11-25 created in round 62 by line 13.
- 2026-12-02 `uses` repointed from S41001 to S42129 (agent C, PR 27). S42129 carries clauses 2-3 of S41001 word for word and is refereed; this card does not use the corrected last sentence of clause 1.
