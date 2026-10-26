---
id: S0303
aliases: [S0303]
kind: theorem
title: "a bound Omega(n^alpha) at any fixed Dicke layer gives chi(T^m) = Omega(m^alpha), no log loss"
status: refereed
priority: normal
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0302]
assumes: []
concludes: []
related: [S0045, S0023, S0043]
proofs: [writeup/series/01_transfer.tex]
referees: [attacks/round29-depth/09-referee-01.md, attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [Dicke, transfer, T-state, lower-bound]
lean:
statement_sha: 1c27b771a8181928
---

## Statement

If $\chi(D^n_k)=\Omega(n^\alpha)$ for some fixed $k$ and $\alpha>0$, then $\chi(T^{\otimes m})=\Omega(m^\alpha)$. In particular a bound $\omega(n^2)$ at any fixed layer gives $\omega(m^2)$ for the magic state.

## Description

Note 1, Corollary 2, item 1: put $m=4(n-h(n))\le4n$ in [[S0302]] and use monotonicity of $\chi(T^{\otimes m})$ in $m$. This is the form of the reduction the Dicke program works toward; Farrokh's working goal [[S0045]] is the case $k=5$, $\alpha=2+\epsilon$, which transfers through [[S0043]] with constant $28$ or through this card with constant $4$. No explicit state of any kind has a proved superquadratic exact rank, so a superquadratic bound at a fixed layer would be the first.

## Evidence

`writeup/series/01_transfer.tex` (Corollary 2, item 1).

## History

- 2026-10-02 card created from Note 1 of the Dicke series.
