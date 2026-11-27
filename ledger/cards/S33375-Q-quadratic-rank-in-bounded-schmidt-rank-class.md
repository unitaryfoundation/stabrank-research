---
id: S33375
aliases: [S33375]
kind: question
title: is the rank of W_a (x) W_b over terms of bounded Schmidt rank across L|R (already products) at least c ab
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0301]
related: [S0339, S0338, S32941, S33372, S33373, S0350]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound]
lean:
statement_sha: dcc576f444e9e157
---

## Statement

Fix $j\ge0$. Is there $c_j>0$ such that for all $a,b\ge1$ every decomposition of $\psi_{a,b}$ into stabilizer states whose reduced states on the first $a$ qubits have rank at most $2^j$ has at least $c_j\,ab$ terms? The case $j=0$ (all terms products across the split) is already open.

## Description

Route file Section 2 (Q18). A class version of [[S0339]]. Known for $j=0$: at least $\max(\frac{14}{11},\frac3{2+9/(4a)})\lceil b/2\rceil$ terms ([[S32941]], [[S33372]], with monotonicity in $a$), and symmetrically in $a,b$; the product of pair decompositions gives $\lceil a/2\rceil\lceil b/2\rceil$. [[S33373]] shows that contraction of one side with weighted stabilizer bras cannot certify more than a factor $\frac{2^{j+1}+1}{2^{j+1}}$ over $\chi$ of the other factor, and for products all one-sided bras carry only "at least $\chi(W_b)$ terms outside every hyperplane avoiding $W_a$", which is tight on the pair product. A proof must use both sides at once, or the coefficients. A positive answer would be a quadratic bound in a natural class; it does not bear directly on [[S0338]], because if $\lambda(a)=\frac12$ optimal decompositions are maximally entangled up to $o(b)$ terms ([[S32920]]).

## Evidence

`attacks/round52-first-rungs/18-theorem-A-general-a.md`, Sections 1.5 and 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **stalled**: slice-level Theorem CC on light slices <e_j|_B of product decompositions of W_m x W_m (trying to lower Lambda(K) to Lambda(m)) breaks because CZ-twisted terms on Y_B can cancel in small minimal zero-sums on every weight-1 slice (constrained in dimension by [[S40525]]), while a low-d(alpha) sub-sum already agrees with W_m x W_m on Lambda_1^A x Lambda_1^B.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: Robust Shell-E_infinity theorem ([[S40680]], [[S40681]]) gives P_0(a,b) >= (1/32) max(a^(2/5) ceil(b/2)^(4/5)/(log2(2a))^(1/5), b^(2/5) ceil(a/2)^(4/5)/(log2(2b))^(1/5)) with factor 2^(-j) at Schmidt rank <= 2^j (removing 2^(-O(sqrt log m)) at a=b=m), shatters 4/3 at layer 3 (m^(34/25-o(1))), and reaches m^(2-(4/5)^(J-1)-o(1)) for J-block products, while E-AND_A lifts P_0(m,m) to m^(3A/(2A+1)) ([[S40682]]); unconditionally, shell width sqrt(32 K log m) from [[S40484]](b) caps a=b=m at m^(6/5).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md` **partial**: Average-Schmidt-Rank Shell-E_infinity ([[S40921]], [[S40922]]) strengthens [[S40681]] from worst-case Schmidt rank 2^j (loss 2^(-j)) to average Schmidt rank bar S (loss bar S^(-3/5)), giving |T| >= (1/64) bar S^(-3/5) m^(6/5) / (log2(2m))^(1/5) for W_m tensor W_m (superlinear up to bar S << m^(1/3)/log^(1/3) m) and |T| >= bar S^(-3/5) m^(34/25-o(1)) at layer 3; quadratic rank ab at a = b = m still hits the single-block E_infinity(d) = Omega(d^2/log d) ceiling.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 18.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
