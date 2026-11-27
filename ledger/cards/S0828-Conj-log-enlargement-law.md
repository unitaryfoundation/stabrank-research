---
id: S0828
aliases: [S0828]
kind: conjecture
title: Conj - logarithmic enlargement law - every L_V has relaxed exponent O(log nM) inside some span of dimension (nM)^C
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0741]
related: [S0746, S0426, S0132, S0157, S0829, S0831, S0826, S0824]
proofs: []
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [conjecture, relaxed, enlargement, log-law, round29]
statement_sha: 86878b9960041372
---

## Statement

There are constants $C,C_0\ge1$ such that for every $n$ and every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ of dimension $M$ some stabilizer-spanned $V'\supseteq V$ with $\dim V'\le(nM)^C$ satisfies $\varpi^{e}L_V\subseteq L_S(V')$ with $e=\lceil C_0\log_2(2nM)\rceil$.

## Description

The relaxed form of [[S0426]] / [[S0132]]: implied by them ($V'=V$), but it survives their refutation by route 03's two-strand chains, which have $a_{\max}=(M+2)/2$ yet relaxed exponent $0$ at dimension $M+1$ ([[S0826]]). Consistent with every known family: sieve pairs (exponent $0$ at linear cost, [[S0824]]), sign chains ([[S0826]], [[S0827]]), towers (presented depth $2\log_2M$). The factor $n$ in the dimension is necessary for exponents $\le1$ ([[S0824]]). Gives superpolynomial $\chi(T^{\otimes m})$ ([[S0831]]).

## Evidence

`attacks/round29-depth/11-enlargement.md` Definition A.0, Proposition A.1(2).

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 checked by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 9): well-formed, consistent with the known families; no change.
- 2026-10-10 round 29 route 19 (referee route 32): holds on every sign chain with exponent $0$ at dimension $(nM)^3$ ([[S0983]]); the division lemma [[S0985]] would change only its constants ([[S0986]]).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
