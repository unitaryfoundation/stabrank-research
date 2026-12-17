---
id: S47965
aliases: [S47965]
kind: theorem
title: "Exact T upper exponent at most log2(1458 + 191163085434553^(1/5))/28 = 0.395986937592... below 0.396"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S47964]
assumes: []
concludes: []
related: [S0006, S0014, S47962, S47963, S43105]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: 60351e1193cbb6f8
---

## Statement

Let $H=191\,163\,085\,434\,553$. The exact complex stabilizer rank exponent of the T state ([[S0001]], [[S0300]]) satisfies
$$
 c_T\le\frac{\log_2(1458+H^{1/5})}{28}<0.396 .
$$

## Description

Use a central six-qubit magic cat with six more copies attached to it by stabilizer contractions. In the three-term expansion of the center ([[S0007]]), the two full even-support terms cost at most $1458$ together. Group occurrences of the remaining term in fives and apply [[S47964]]. The resulting bound for powers of the 30-qubit cat gives a stronger exponent than [[S47963]] or [[S0006]].

## Evidence

Section 6, especially Section 6.4 for the binomial sum and the asymptotic argument. The verifier checks the final strict numerical comparisons by integer powers.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
