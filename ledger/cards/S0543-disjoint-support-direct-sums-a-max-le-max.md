---
id: S0543
aliases: [S0543]
kind: lemma
title: disjoint-support direct sums - a_max(V' + V'') <= max(a_max(V'), a_max(V'')), with equality across a coordinate hyperplane
status: refereed
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0422]
assumes: []
concludes: []
related: [S0104, S0124, S0426, S0701, S0703]
proofs: [attacks/round28-amax/01-adversary.md#lemma-30]
referees: [attacks/round29-depth/17-referee-r28-01.md]
superseded_by:
tags: [exchange-depth, a-max, direct-sum, round28]
lean:
statement_sha: 159296e75f16af66
---

## Statement

Let $V',V''\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned with disjoint supports and $V=V'\oplus V''$. Then $L_V=L_{V'}\oplus L_{V''}$, $L_S(V)\supseteq L_S(V')\oplus L_S(V'')$, and $a_{\max}(V)\le\max(a_{\max}(V'),a_{\max}(V''))$. If the two supports are separated by a coordinate hyperplane then $L_S(V)=L_S(V')\oplus L_S(V'')$ and equality holds.

## Description

Direct sums never beat the law $A(M)\le2\log_2M$ ([[S0426]]): $\max(a',a'')\le2\log_2\max(M',M'')\le2\log_2(M'+M'')$. The inclusion is immediate (more rays, smaller quotient); the equality case is the restriction argument of [[S0422]] (a stabilizer state restricted to a flat is a stabilizer state or $0$). Together with the tensor sub-additivity [[S0104]] this closes the two "assembly" operations: a super-logarithmic span cannot be assembled from shallow pieces by products or disjoint sums; it must be a genuinely new span, and by [[S0540]]/[[S0541]] its growth comes from adjoining states constant on the atoms of a sub-span.

## Evidence

- Proof: `attacks/round28-amax/01-adversary.md`, Lemma 3.0(ii).

## History

- 2026-10-06 created in round 28 by route 01 (adversary).
- 2026-10-10 refereed Correct by round 29 route 17 (`attacks/round29-depth/17-referee-r28-01.md` Section 2): $L_V=L_{V'}\oplus L_{V''}$ coordinatewise, inclusion of stabilizer lattices, and the equality case (each half of a ray across a coordinate hyperplane is a ray or $0$ of the corresponding summand) re-derived; any affine separating hyperplane works after a monomial change of coordinates. It is the case $\gamma=0$ of the refereed glue lemma ([[S0701]], [[S0703]](iii)). Status set to refereed.
