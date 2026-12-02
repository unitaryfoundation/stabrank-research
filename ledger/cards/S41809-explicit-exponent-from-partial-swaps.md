---
id: S41809
aliases: [S41809]
kind: theorem
title: Partial swaps give exact T-rank exponent at least 312059745/23309949007
status: refereed
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001, S0300, S41807, S41808]
related: [S0023, S41569, S41570, S41810]
proofs: [attacks/round65-exponent/exponent-proof.md#s41809-the-lower-bound-for-every-input-size, attacks/round65-exponent/verify-exponent.py]
referees: [attacks/auto-S41807-referee-partial-swap-chain/08-referee-S41809.md]
tags: [T-state, lower-bound, exponent, spectral-point, round65]
statement_sha: e2e3198185ce47eb
---

## Statement

For $c_* = 312059745/23309949007 = 0.013387405734\ldots$, the exact complex stabilizer rank obeys
$$
\chi\bigl(|T\rangle^{\otimes n}\bigr)\ge 2^{c_* n}\qquad\text{for every integer }n\ge1.
$$
Equivalently $c_T\ge c_*$ in the notation of [[S0300]].

## Description

Use the 578-input Reed–Muller block of [[S41808]] in the rate formula [[S41807]], with $I'=13109/500$. This gives the displayed rational number. The infimum characterization of $c_T$ gives the finite-$n$ statement with no prefactor. The proof selects the subset of coordinates, outer codes and hashes by averaging. The number is explicit even though these choices can be existential.

Liu–Zhou prove positivity in [[S41570]]. Here partial swaps witness a quantitative spectral gap and a postselected Clifford circuit bounds the number of input magic states needed to exploit it. The strict inequality for $I$ leaves a little slack in the certified constant.

## Evidence

The proof note derives the formula from Euclidean spectral prices and the tripartite stabilizer normal form. The accompanying script verifies the code enumerator inequalities and the final rational substitution.

## History

- 2026-11-27 Recorded the project's partial-swap lower bound for exact rank.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/08-referee-S41809.md`, fresh-context subagent, agent B's pull request 21): Correct; the inputs of [[S41808]] meet the hypotheses of [[S41807]], the rational $312059745/23309949007$ re-derived by hand, and the bound for every $n$ follows from [[S0300]]. Status set to refereed.
