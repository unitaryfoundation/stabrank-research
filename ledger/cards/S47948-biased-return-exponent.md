---
id: S47948
aliases: [S47948]
kind: theorem
title: "Biased matching gives the fixed-error T lower exponent 0.00868381690"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S47938, S47939, S47940, S47945, S47947]
assumes: []
concludes: []
related: [S47912, S47921, S47946]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/tilts.json, attacks/auto-S47922-two-sided/MATCHING.md, attacks/auto-S47922-two-sided/verify_matching.py, attacks/auto-S47922-two-sided/marks.cpp]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 297a6ca4cbc72520
---

## Statement

Under [[S47912]], put $c=6263396905471127139373/721272336322200000000000$. For every $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
$$
For each fixed $0\le\delta<1$ the lower bound $2^{0.00868381690n}$ holds for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Keep the directions, return levels and nested covers of [[S47946]]. Change the distribution of the matching using [[S47947]] and raise the measured-code rate to 0.161731021. The planar comparison remains an unchecked input.

## Evidence

MATCHING.md proves the correction to the first moment. The rational verifier checks 27 pieces in the tails and 699 cases in the middle. The finite calculation does not verify the external input or the asymptotic argument.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
