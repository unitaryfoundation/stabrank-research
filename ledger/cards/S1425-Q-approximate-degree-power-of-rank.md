---
id: S1425
aliases: [S1425]
kind: question
title: is deg_eps0(f) <= C chi(f)^beta for some beta < 1/4, for every 0/1 vector f
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1423]
related: [S1421, S1426, S1346]
proofs: []
referees: [attacks/round29-depth/43-referee-41.md]
superseded_by:
tags: [question, approximate-degree, targets, MOD3, round29]
lean:
statement_sha: 8b61d2f0833ed4c3
---

## Statement

With $\deg_\epsilon$ the approximate degree over $\mathbb F_2$ under the uniform measure on $\mathbb F_2^n$, $\epsilon_0$ the fixed Smolensky constant of [[S1423]], and $\chi$ the exact stabilizer rank over $\mathbb C$: are there $\beta<1/4$ and $C$ such that $\deg_{\epsilon_0}(f)\le C\chi(f)^\beta$ for every $n$ and every $f:\mathbb F_2^n\to\{0,1\}$?

## Description

A polynomial weakening of the approximate-degree law [[S1423]] (which gives every $\beta>0$). The proved bound is $\beta=1+o(1)$ ([[S1421]]), which treats $f$ as an arbitrary Boolean function of the $3r$ features (flat indicator, linear phase bit, quadratic phase bit) of its $r$ terms; the waste is that $f$ is the indicator of a $\mathbb Q(i)$-linear form in those features that is $\{0,1\}$-valued on every realisable pattern (with independent features this forces dependence on a single term). Any $\beta<1/4$ gives the goal through [[S1426]], by a route using neither depth nor Dicke layers. The whole difficulty is the geometry of the dependencies among the flats and quadrics of the terms.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Question 3.2.

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 checked by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section Questions): well posed. Statement (unbuilt) amended: old "Is there $\beta<1/4$ and $C$ such that $\deg_{\epsilon_0}(f)\le C\chi(f)^\beta$ for every $n$ and every $f:\mathbb F_2^n\to\{0,1\}$ (notation of [[S1423]])?", new: the same question with the field ($\mathbb F_2$, uniform measure), $\epsilon_0$ (the fixed pair of S1423) and $\chi$ (exact, over $\mathbb C$) stated explicitly. Question, status stays `stated`.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
