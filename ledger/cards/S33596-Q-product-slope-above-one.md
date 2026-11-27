---
id: S33596
aliases: [S33596]
kind: question
title: is the product slope lambda_0(a) = lim_b P_0(a,b)/b larger than 1 for some a
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33590]
related: [S33375, S33440, S33593, S33595, S33372, S32941]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, product-class, two-sided]
lean:
statement_sha: 65c7f8d5a6159ae7
---

## Statement

With $P_0(a,b)$ the least number of terms of a decomposition of $W_a\otimes W_b$ into products of stabilizer states on the two factors and $\lambda_0(a)=\lim_bP_0(a,b)/b$ ([[S33590]]): is $\lambda_0(a)>1$ for some $a$?

## Description

Line 32, Section 2 (Q32b), the first milestone towards Q18 ([[S33375]]), which asks for $\lambda_0(a)\ge c\,a$. Known: $\max(\frac7{11},\frac3{4+9/(2a)})\le\lambda_0(a)\le\frac12\lceil a/2\rceil$ for $a\ge3$ ([[S32941]], [[S33372]]). Every argument that contracts $L$ alone certifies at most slope $1$ at fixed $a$ ([[S33440]] (2)), so a yes needs both sides. By [[S33593]], a decomposition of size $\le(2+2\varepsilon)B$ ($B=\lceil b/2\rceil$, $A=\lceil a/2\rceil$) leaves at least $\frac{A-2-2\varepsilon}{A-1}B$ terms outside every basis of its $L$-factors, so its $L$-factors are spread over the $N_{a-1}$ stabilizer states of the odd sector; a no would need such spread decompositions to exist with $O(b)$ terms for every $a$, which would also refute Q18.

## Evidence

`attacks/round52-first-rungs/32-two-sided-products.md`, Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: [[S40681]] gives P_0(a,b) >= (1/32) a^(2/5) ceil(b/2)^(4/5) / (log2(2a))^(1/5) (superlinear once a >> b^(1/4)), but for fixed constant a as b -> infinity this yields only O_a(b^(4/5)), short of > b.

## History

- 2026-11-22 created in round 52 (wave 3) by line 32.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
