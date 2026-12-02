---
id: S41582
aliases: [S41582]
kind: theorem
title: reduction - a robust fixed-layer Dicke bound at delta = n^(-C) gives chi_delta(T^M) = Omega((M / log M)^beta) at every constant delta <= 1/4, so S0046 implies the approximate form of S0023
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0004, S0040, S4233, S41577, S41581]
assumes: [S0046]
concludes: [S0023, S41800]
related: [S0045, S41443]
proofs: [attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md]
referees: [attacks/auto-S41576-referee/01-referee-S41582.md]
superseded_by:
tags: [reduction, Dicke, transfer, T-state, approximate-rank, error-reduction, round64]
lean:
statement_sha: 23db0d4644dace69
---

## Statement

Let $k\ge1$ and $\beta,C>0$ be fixed. If $\chi_{n^{-C}}(D^n_k)\ge n^\beta$ for all large $n$, then for every $0<\delta\le\frac14$: $\chi_\delta(T^{\otimes M})=\Omega\big((M/\log M)^\beta\big)$. In particular [[S0046]] implies $\chi_\delta(T^{\otimes M})\ge M^{2+\epsilon'}$ for large $M$ at every constant $\delta\le\frac14$, the approximate form of [[S0023]].

## Description

Proof. By [[S4233]] with $\delta'=n^{-C}$: $\chi_{\delta'/2}(T^{\otimes m})\ge\chi_{\delta'}(D^n_k)\ge n^\beta$ for $m=m(n)=O(n\log n)$ (fixed $k$ and $C$). Take $\ell>C+1$ and $M=15^\ell m$. By [[S41581]], $\chi_\delta(T^{\otimes M})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})$ with $\delta_\ell=O(M^{-\ell})\le n^{-C}/2$ for large $n$, and $\chi_{\delta_\ell}\ge\chi_{\delta'/2}$ since the error is smaller. So $\chi_\delta(T^{\otimes M})\ge\frac12n^\beta$ with $M=O(n\log n)$. Values of $M$ in between are covered by monotonicity in the number of qubits ([[S41577]]).

What is new. [[S4233]] already carries `assumes: S0046`, `concludes: S0023`, but its proof delivers only the exact form and the approximate form at $\delta=n^{-C}/2$: the smallness of $\delta$ needed by the Dicke-to-T transfer was not recoverable. Error reduction recovers it. The same argument upgrades any transfer into T-powers that loses an inverse polynomial in $\delta$.

It does not make [[S0046]] easier. The unconditional constant-$\delta$ Dicke bounds ([[S41443]]) are far below quadratic at fixed $k$.

## Evidence

`attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`, Section 3.2.

## History

- 2026-11-26 created. Not refereed.
- 2026-11-27 Added [[S41800]] as the explicit fixed-error conclusion of this reduction.
- 2026-12-02 referee (`attacks/auto-S41576-referee/01-referee-S41582.md`, fresh-context subagent): Correct, taking S4233, S41577 and S41581 as stated. Chain recomputed: $\delta_\ell<0.88\,m(n)^{-\ell}\le n^{-C}/2$ once $n^{\ell-C}\ge1.76$, so any integer $\ell>C$ works; the proof needs $M(n)\ge n$, which holds for the explicit T-count bound; the constant is independent of $\delta\le\frac14$. S0046 supplies the hypothesis under either reading of its "$\delta=n^{-O(1)}$". S0023 in `concludes` is now a proved theorem, so the live target is S41800. Status set to refereed; `ledger/build.py` not yet re-run.
