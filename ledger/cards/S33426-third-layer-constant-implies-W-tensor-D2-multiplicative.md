---
id: S33426
aliases: [S33426]
kind: theorem
title: S0351 (c*_3 > 0) implies MW(1) (S33306) - chi(W_a (x) D^b_2) >= (c^(3)/2) a chi(D^b_2)
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309, S33284]
assumes: [S0351]
concludes: [S33306]
related: [S33427, S33424, S0339]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md, attacks/round52-first-rungs/25-referee-15.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, product, multiplicativity, reduction]
lean:
statement_sha: d458a2f901699318
---

## Statement

If $c^*_3>0$ ([[S0351]]), then with $c^{(3)}$ as in [[S33284]], $\chi(W_a\otimes D^b_2)\ge\frac{c^{(3)}}2\,a\,\chi(D^b_2)$ for all $a\ge1$, $b\ge2$, and $c^{(3)}>0$; in particular [[S33306]] holds.

## Description

Reduction card for the first of the two facts stated without a card in the Description of S33306 (route file of line 15, Section 1.10, Remarks). Split $B=B_1\sqcup B_2$ with $|B_1|=\lfloor\frac b2\rfloor$. The Pauli projection $\frac12(1-Z^{B_1})$ keeps the weight-two strings with one end in each part, so it maps $\delta_{B,2}$ to $W_{B_1}\otimes W_{B_2}$, and $\chi(W_a\otimes D^b_2)\ge\chi(W_a\otimes W_{\lfloor b/2\rfloor}\otimes W_{\lceil b/2\rceil})\ge c^{(3)}a\lfloor\frac b2\rfloor\lceil\frac b2\rceil$. Then $\lfloor\frac b2\rfloor\lceil\frac b2\rceil\ge\frac{b^2-1}4\ge\frac12\binom b2\ge\frac12\chi(D^b_2)$. By [[S33284]], $c^{(3)}\ge c^*_3>0$. Here the condition $a\le b$ of S33306 is not needed.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10; checked in `attacks/round52-first-rungs/25-referee-15.md`, Section 1.7.

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
