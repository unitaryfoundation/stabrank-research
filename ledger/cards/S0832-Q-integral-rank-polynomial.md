---
id: S0832
aliases: [S0832]
kind: question
title: Q - is the integral rank polynomial in the stabilizer rank, chi_R(t) <= (n chi(t))^C for every integral t?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0820]
related: [S0828, S0833, S0834, S0824, S0125, S0134]
proofs: []
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [question, integral-rank, relaxed, round29]
statement_sha: 2e6043e92504a9cc
---

## Statement

Is there $C\ge1$ such that every integral $t\in R^{2^n}$ satisfies $\chi_R(t)\le(n\,\chi(t))^C$?

## Description

The depth-$0$ enlargement law: equivalent, up to $C\mapsto C+1$, to "every $L_V$ has relaxed exponent $0$ at dimension $(n\dim V)^C$" (route file Proposition A.2). The factor $n$ cannot be dropped: the sieve target has $\chi=2$ and $\chi_R\ge\lfloor\frac{n-1}2\rfloor$ ([[S0824]]). A positive answer to [[S0834]] (multiplicativity on products of quadric level sets) would answer this **no** via sieve towers with $\sqrt n$ levels; S0828 still holds on the tower spans $V_2^{\otimes m}$ themselves ($a_{\max}=2\log_2M$, [[S0125]]), though whether it holds on the rank-attaining spans of $t_2^{\otimes m}$ depends on $\chi(t_2^{\otimes m})$, open ([[S0134]]).

## Evidence

`attacks/round29-depth/11-enlargement.md` Proposition A.2, Question B5.6.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 checked by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 9): equivalence up to $C\mapsto C+1$ checked; Description softened on S0828.
- 2026-10-10 round 29 route 19 (referee route 32): evidence for a negative answer, [[S0990]], [[S0991]] (multiplicative integral rank on quadric products would make the depth-$0$ law fail at $m$ about $\sqrt n$); a division lemma would give it at bounded depth only ([[S0986]]).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
