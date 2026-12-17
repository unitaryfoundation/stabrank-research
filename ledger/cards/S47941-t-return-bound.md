---
id: S47941
aliases: [S47941]
kind: theorem
title: "Return positions give the fixed-error T lower exponent 0.00868362120"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47925, S47938, S47939, S47940]
assumes: []
concludes: []
related: [S47912, S47921, S47936]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/backedges.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 9bc84afc14a6daca
---

## Statement

Under [[S47912]] take $c=81071435371455282449/9336132175749600000000$. For every nonzero $n$-qubit vector $v$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
Consequently $\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}$ for all $n\ge1$ and $0\le\delta<1$. For fixed error below one, $2^{0.00868362120n}$ is a lower bound at all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Apply [[S47940]] in the middle interval of [[S47939]]. Check the sufficient polynomial inequality for both cases separately. In the tails use [[S47938]]. The planar comparison [[S47912]] remains an unchecked import.

## Evidence

Section 18.3 gives the parameters. The return verifier checks both marked distributions and 179 middle rows across 20 bands plus the two tails on a total of 373 pieces using rational arithmetic.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
