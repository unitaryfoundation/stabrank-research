---
id: S0687
aliases: [S0687]
kind: question
title: Q is a_max(V) <= 2n for every stabilizer span on n qubits
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100]
assumes: []
concludes: []
related: [S0683, S0684, S0685, S0686, S0680, S0681, S0667]
proofs: []
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [question, 2-adic, qubits]
statement_sha: f2a3a687603df045
---

## Statement

Let $a^*(n)=\max\{a_{\max}(V):V\subseteq\mathbb Q(i)^{2^n}\text{ stabilizer-spanned}\}$. Is $a^*(n)\le2n$ for all $n$?

## Description

The sharpest open form of Question 3.7 of round 28 route 01 ("$a^*(n)\le n$?"), which route 03's two-strand chains answer negatively ($a^*(11)\ge12$, $a^*(n)\ge2n-2\lceil\log_2n\rceil-4$; pending referee). Known: $a^*(1)=0$, $a^*(2)=1$, $a^*(n)\ge n$ for $n=3,4,\ge6$ (S0683). Upper bounds: none in $n$ alone except the trivial $n2^n$ ($a_{\max}\le M\log_2M$, S0103); S0685 would give $2n$ (S0686). The $\log$ in the lower bound is the level register of the two-strand chains; one naive compression without it loses depth (route file Computation 6.8.2). For the stabilizer-rank route a bound in $n$ alone is useless (route 01 S0634, route file Proposition 6.2): the question is structural, not on the path to the goal.

Referee correction (route 14, `attacks/round29-depth/14-referee-04.md` S0687): the Statement bundles two questions, and the reduction S0686 (from S0685) answers only the first. So `concludes: [S0687]` on S0686 would overclaim, and README rule 6 asks for one claim per card. Since the card is not yet built, the coordinator should replace the Statement before the first build by: *Let $a^*(n)=\max\{a_{\max}(V):V\subseteq\mathbb Q(i)^{2^n}\text{ stabilizer-spanned}\}$. Is $a^*(n)\le2n$ for all $n$?* The sharper "is $a^*(n)=2n-\Theta(\log n)$?" is a follow-up. If it is wanted as a card, route 14's block S0880 to S0899 has room, but none is created here. If the Statement cannot be changed, S0686 should drop `concludes: [S0687]`.

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Sections 1, 3, 6.8; `attacks/round29-depth/03-catch-up.md` Corollary 3.4(4).

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 route 14 referee: Statement to be narrowed to the single question $a^*(n)\le2n$ before the first build (see Description). Question, so status unchanged.
- 2026-10-10 coordinator: Statement narrowed as the referee asked, before the first build; the sharper "$a^*(n)=2n-\Theta(\log n)$?" stays an uncarded follow-up (lower bound $2n-2\lceil\log_2n\rceil-4$ is [[S0667]], refereed).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
