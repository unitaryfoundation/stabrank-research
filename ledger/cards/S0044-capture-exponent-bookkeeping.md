---
id: S0044
aliases: [S0044]
kind: lemma
title: capture exponent a < k/2 gives superquadratic chi_delta(D^n_k)
status: proved
date: 2026-09-27
round: attacks/round23-capture
uses: [S0004, S0040, S0041]
proofs: [attacks/round23-capture/README.md]
tags: [capture, Dicke]
statement_sha: d8390143c9539d91
---

## Statement

If $\mathrm{cap}_M(D^n_k)\le C\,M^a\,F(D^n_k)$ for all $M$, with $F(D^n_k)=\rho_k\binom nk^{-1}$, then $\chi_\delta(D^n_k)\ge\big((1-\delta^2)\binom nk/(C\rho_k)\big)^{1/a}=\Omega(n^{k/a})$. Superquadratic needs $a<k/2$: $a<3/2$ at $k=3$, $a<5/2$ at $k=5$. Always $a\ge1$.

## Description

The bookkeeping behind rounds 23–24. At $k=5$ an exponent strictly below $5/2$ suffices, which is why every round-23 tool capped at $a=2$ was re-examined at $k=5$ (round 24). All structured adversaries tried have $a=1+o(1)$ on the layer, but no bound for all approximants is known ([[S0046]]).

## Evidence

`attacks/round23-capture/README.md` (Target); `attacks/round24-k5/01-audit.md`.

## History

- 2026-10-02 card created (backfill of round 23).
