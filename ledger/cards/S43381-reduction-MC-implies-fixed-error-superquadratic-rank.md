---
id: S43381
aliases: [S43381]
kind: theorem
title: reduction - Conjecture MC (S43380) implies S41800, chi_delta(T^n) >= min(1, eta/2C) n^(2+eps) for every delta < 1
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S4581-multi-cluster-iteration
uses: [S0040, S4554]
assumes: [S43380]
concludes: [S41800]
related: [S4581, S4552, S41811, S42901]
proofs: [attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form]
referees: [attacks/auto-S4581-multi-cluster-iteration/referees.md#02-referee]
superseded_by:
tags: [reduction, chain, capture, approximate-rank, T-state]
lean:
statement_sha: 10a60d13bdc21f6d
---

## Statement

If Conjecture MC ([[S43380]]) holds with constants $\epsilon,\eta,C$, then for every $0\le\delta<1$, $\chi_\delta(T^{\otimes n})\ge\min\big(1,\frac\eta{2C}\big)n^{2+\epsilon}$ for all sufficiently large $n$; in particular [[S41800]] holds.

## Description

Take a list of $t=\chi_\delta(T^{\otimes n})\le n^{2+\epsilon}$ stabilizer states capturing $1-\delta^2$ ([[S0040]]). Apply MC and replace each term $s$ by the normalised $Q_gs$ when it is nonzero: a projected stabilizer state is $0$ (if $gs=s$), $s$, or $2^{-1/2}$ times a stabilizer state, so the new list has span $Q_gV$, loses the at least $n^{1+\epsilon}$ fixed terms, and keeps mass $\|P_{Q_gV}v\|^2\ge2^{-C}$ times the old. This is the step of the chain of [[S4552]] with a multi-cluster generator. The mass stays above $2^{-\eta n}$ for $\lfloor(\eta n-\log_2\frac1{1-\delta^2})/C\rfloor+1$ steps and the list stays nonempty, so $t>\frac{\eta n-b}Cn^{1+\epsilon}$ with $b=\log_2\frac1{1-\delta^2}$. Proof: the proof file, Lemma 1 and Theorem 2.

## Evidence

Proof file, Theorem 2.

## History

- 2026-12-02 created by agent D (claim PR #111, ids S43380-S43419).
- 2026-12-02 refereed: fresh-context referee, Correct (optional nits applied: $b$ for $O(1)$, [[S4552]] moved from uses to related, the role of $\eta n\ge2b$); `attacks/auto-S4581-multi-cluster-iteration/referees.md#02-referee`.
