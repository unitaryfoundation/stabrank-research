---
id: S0820
aliases: [S0820]
kind: definition
title: integral rank chi_R(t) - fewest stabilizer states with an R-integral combination equal to t
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100]
related: [S0741, S0175, S0176, S0821, S0060]
proofs: []
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [definition, relaxed, integral-rank, round29]
statement_sha: 3450e153fd105663
---

## Statement

For $t\in R^{2^n}$, $R=\mathbb Z[i]_{(\varpi)}$, the *integral rank* $\chi_R(t)$ is the least $K$ such that $t=\sum_{i=1}^Kr_is_i$ with $s_i$ unit-entry stabilizer states and $r_i\in R$. For $g:\mathbb F_2^n\to\mathbb F_2$, $\rho_2(g)$ is the least number of flat indicators whose sum over $\mathbb F_2$ is $g$.

## Description

$\chi(t)\le\chi_R(t)\le|\mathrm{supp}\,t|$. The relaxed depth of [[S0741]] is read off it: $e^{(K)}(t)\le e$ iff $\chi_R(\varpi^et)\le K$ ([[S0821]]). So the depth-$0$ enlargement law is the statement that integral rank is polynomial in $n$ and $\chi$. The ring is the localisation $R$ of [[S0100]] and [[S0741]] (odd denominators allowed), not $\mathbb Z[i]$; unit-entry representatives of a ray differ by units of $R$, so $\chi_R$ is well defined. $\rho_2$ is the $\mathbb F_2$ flat rank, read as the shadow rank of [[S0060]]; $\chi_R\ge\rho_2$ ([[S0821]](ii)) is the direction in which S0060 bounds $2$-integral decompositions.

## Evidence

`attacks/round29-depth/11-enlargement.md` Definition 0.1.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 1): ring and normalisation consistent with S0100/S0741; Description note on $R$ and S0060 added; S0060 added to `related`.
