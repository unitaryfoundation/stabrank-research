---
id: S0186
aliases: [S0186]
kind: conjecture
title: Conj: every rank-attaining decomposition of W_n has 2-adic depth <= 2
status: stated
priority: parked
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0004, S0030, S0041, S0185]
related: [S0056, S0057]
proofs: []
referees: []
superseded_by:
tags: [W-state, exact, 2-adic, exchange, open]
statement_sha: 57309bf7518aa85d
---

## Statement

For every $n$, every rank-attaining decomposition $W_n=\sum_{l\le\lceil n/2\rceil}b_l\tau_l\mathbf 1_{A_l}$ has $\min_lv_\varpi(b_l)\ge-2$.

## Description

The cleanest instance of "optimal decompositions are shallow" ([[S0056]] in spirit): proved for $n\le6$ and reduced to odd $n$ by [[S0185]](ii); the known bound for odd $n$ is lossy by $2$ per two coordinates. The mechanism expected to prove it is the one of [[S0185]](v): a depth-$4$ configuration at rank $3$ needs halves of a flat that are level sets of quadratics, incompatible with a support of $n$ points inside a flat of size $2^{n-1}$. A counterexample would be a depth-$4$ optimal decomposition of $W_7$ (first odd case not covered).

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` Conjecture 4.5.

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
