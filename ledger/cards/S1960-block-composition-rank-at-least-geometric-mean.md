---
id: S1960
aliases: [S1960]
kind: proposition
title: chi(F o g) >= max(chi(F), chi^pm(g)) >= (chi(F) chi^pm(g))^(1/2) - S1486 holds as stated with c = 1/2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373, S1707]
related: [S1486, S1425, S1423, S1961, S1964, S1966]
proofs: [attacks/round30-structure/18-block-composition.md]
referees: [attacks/round36-referee/referee-N109.md]
superseded_by:
tags: [composition, approximate-degree, lower-bound, round30]
statement_sha: 631a5d0cc47a2806
---

## Statement

In the notation of [[S1486]] ($F:\mathbb F_2^k\to\{0,1\}$ depending on every input, $g:\mathbb F_2^m\to\{0,1\}$ nonconstant, $\chi^\pm(g)=\min(\chi(g),\chi(\mathbf 1-g))$): $\chi(F\circ g)\ge\max(\chi(F),\chi^\pm(g))\ge(\chi(F)\,\chi^\pm(g))^{1/2}$. So the question of [[S1486]] has answer yes with $c=\frac12$.

## Description

Both lower bounds are already in [[S1486]]'s Description and in [[S1707]](b): restrict every block to a line on which $g$ is nonconstant (an affine change of coordinates, a Clifford permutation, then slices, [[S0373]](1)) to get $F$; fix all blocks but one at points making $F$ depend on the remaining input to get $g$ or $\mathbf 1-g$. Then $\max(a,b)\ge\sqrt{ab}$. The point of the card is the reading: no block composition is "strongly submultiplicative" in the sense of S1486, so composition cannot refute [[S1425]] in one step. What a counterexample through composition needs is **iteration**: a tower $f_L=F\circ f_{L-1}$ whose rank grows slowly while $\deg_\epsilon$ multiplies. The bound $\max$ alone allows bounded rank along a tower; a multiplicative bound $\chi(F\circ g)\ge c\,\chi(F)\chi^\pm(g)$, or $\chi(F\circ g)\ge\chi(F)^a\chi^\pm(g)$ with $a>0$, would give exponential growth $\chi(f_L)\ge\chi(F)^{aL}$. Those forms are the open question [[S1966]]; the proved gain beyond the maximum is $+1$ ([[S1964]]).

## Evidence

`attacks/round30-structure/18-block-composition.md` Proposition 0.1.

## History

- 2026-10-10 created in round 30 by route 18.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N109.md`): Correct. Line restriction gives $F$; fixing the other blocks gives $g$ or $\mathbf 1-g$; both re-derived. AM-GM-type step trivial. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
