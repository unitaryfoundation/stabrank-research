---
id: S38054
aliases: [S38054]
kind: conjecture
title: Conj IL-abs - absolute increment law - chi(W_a (x) D^b_2) >= chi(W_(a-2) (x) D^b_2) + c_0 b^(1+eps) for b/2 <= a <= b
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37911, S38055, S38056, S38050, S38053, S37665, S33303, S0622]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, increment, open]
lean:
statement_sha: 14e32ee467918b35
---

## Statement

There are $\epsilon\in(0,1)$, $c_0>0$ and $b_0$ such that for all integers $b\ge b_0$ and $a$ with $\lceil b/2\rceil\le a\le b$,
$$\chi(W_a\otimes D^b_2)\ \ge\ \chi(W_{a-2}\otimes D^b_2)+c_0\,b^{1+\epsilon}.$$

## Description

The numeric shadow of the absolute sharing law [[S37911]]. It is implied by S37911 ([[S38056]]) and implies [[S0622]] at $k=3$ ([[S38055]]); the descent of [[S37912]] uses only the increments.

**Restatement check.**
1. **It is S37911 without optimality.** S37911 with "decomposition into $\chi$ terms" replaced by "any decomposition", and the kill count replaced by $|T|-|T_M|\le\chi(W_a\otimes D^b_2)-c_0b^{1+\epsilon}$, is equivalent to this statement. This is the split construction in S37911's restatement check (1). So it is formally weaker than S37911, and no converse is known.
2. **Not vacuous.** The split gives increments $\le\chi(D^b_2)$, so the conjecture forces $\chi(D^b_2)\ge c_0b^{1+\epsilon}$; this is consistent with [[S37385]] for $\epsilon<\frac15$.
3. **Not uniform in the second factor.** The $W_b$-analogue is false, since increments are $\le\lceil b/2\rceil$. Size-only arguments uniform over a class containing $W_b$ would carry a second layer of exponent $>\frac{11}6$ ([[S38053]](b)).
4. It holds wherever the pair products are optimal at $a$ and $a-2$.
5. **Not a restatement of S0622.** Pascal on two blocks gives $\chi(D^{2m}_3)\le2\chi(D^m_3)+2\chi(W_m\otimes D^m_2)$, so S0622 yields only the averaged form $\chi(W_m\otimes D^m_2)\ge m^{2+\epsilon'}$, for infinitely many $m$. This conjecture asks for every stage.

What separates it from a proof is forced concentration: one pair carrying $b^{1+\epsilon}$ terms that are pair-local or lie in one twist class ([[S38050]]). Averaging cannot supply that below a $\frac32$ second layer ([[S38053]](a)).

## Evidence

`attacks/round57-layer-three/12-sharing-abs.md`, Section 2.

## History

- 2026-11-23 created in round 57 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
