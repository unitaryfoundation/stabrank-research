---
id: S1966
aliases: [S1966]
kind: question
title: is block composition multiplicative up to constants, chi(F o g) >= c chi(F) chi^pm(g), or at least chi(F o g) >= chi(F)^a chi^pm(g) with a > 0 - the form S1425 needs along composition towers
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S1960, S1964]
related: [S1486, S1425, S1423, S1707, S1708, S0134, S0317]
proofs: []
referees: []
superseded_by:
tags: [question, composition, approximate-degree, round30]
statement_sha: d776d9a8cca06cc1
---

## Statement

In the notation of [[S1486]]: (M) is there an absolute $c>0$ with $\chi(F\circ g)\ge c\,\chi(F)\,\chi^\pm(g)$ for all $F$ depending on every input and all nonconstant $g$? (M') Weaker: is there $a>0$ with $\chi(F\circ g)\ge c\,\chi(F)^a\chi^\pm(g)$ for all such $F$ with $\deg_{\mathbb F_2}F\ge2$?

## Description

[[S1486]] as posed is answered by $c=\frac12$ ([[S1960]], from $\chi(F\circ g)\ge\max$). For [[S1425]] the relevant mechanism is iteration: along a tower $f_L=F\circ f_{L-1}$ approximate degree can multiply, and only a bound of type (M) or (M') makes the rank grow exponentially in $L$; the proved gain is additive, $\chi^\pm(F\circ g)\ge\chi^\pm(g)+1$ ([[S1964]]), i.e. linear growth in $L$. (M') excludes affine $F$ on purpose: $\chi(\mathrm{XOR}_k\circ\mathrm{maj}_3)=2=\chi^\pm(\mathrm{maj}_3)$ for all $k$, harmless for degree. Evidence: all exact values of route 18 (Section 2, $\chi(F)\le2$, $\chi^\pm(g)\le2$, $\le6$ qubits) satisfy (M) with $c=\frac12$ trivially and the additive form $\chi(F\circ g)\ge\chi(F)+\chi^\pm(g)-1$; the instances that reach the product and those that stop below it are listed there. The data cannot separate (M) from additive behaviour: on $\le3$ qubits $\chi^\pm\le2$, and every $F$ on $\le3$ inputs has $\chi\le2$, so the first discriminating cases ($\chi(F),\chi^\pm(g)\ge3$) need $k\ge4$ blocks of $m\ge4$ qubits, $16$ qubits. A natural intermediate statement is the additive law $\chi(F\circ g)\ge\chi(F)+\chi^\pm(g)-1$ (the analogue of [[S0317]] for compositions), which would still give only linear growth along towers.

## Evidence

`attacks/round30-structure/18-block-composition.md` Sections 0, 4, 5.

## History

- 2026-10-10 created in round 30 by route 18.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
