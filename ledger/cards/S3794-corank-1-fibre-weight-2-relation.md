---
id: S3794
aliases: [S3794]
kind: lemma
title: Corank-1 fibre with a weight-2 relation gives a_max at most 6
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100]
assumes: []
concludes: []
related: [S2904, S2107, S3795, S3400]
proofs: [attacks/round35-repair/W2-A-note.md#sec-10]
referees: [attacks/round37-referee/referee-R05.md]
superseded_by:
tags: [round35, single-flat, corank-1, mod2-fibre]
lean:
statement_sha: 689199e725d10316
---

## Statement

Let $V$ be the span of $M$ independent Clifford phases $\tau_1,\dots,\tau_M$ on a single flat $A$, and let $a\ne b$. Suppose that for every $t=\sum c_l\tau_l\in L_V$ the element $t'=t-c_a(\tau_a-\tau_b)$ satisfies $\varpi^4t'\in L_S(V)$. Then $a_{\max}(V)\le6$.

## Description

The weight-2 branch of S2904(2), with its input stated as the hypothesis. S2904(2) derives that input on $F_0=K$ of rank $M-1$ from S2162, S2900, S2901; the coordinator review notes that this derivation is unverified at $M=8$ when $\epsilon(A_7)=6$, so the card does not claim it.

Proof: $\varpi^4c_a(\tau_a-\tau_b)=\varpi^4t-\varpi^4t'\in R^A$. Distinct units of $\mu_4$ differ by valuation $1$ or $2$, and $\tau_a\ne\tau_b$ somewhere, so $\varpi^6c_a\in R$. Then $\varpi^6t=\varpi^2(\varpi^4t')+\varpi^6c_a(\tau_a-\tau_b)\in L_S(V)$.

This branch does not use S2465 or any rejected card.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 10.
- `attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md`, Theorem 3.2(1).

## History

- 2026-10-30 created in round 35 by agent W2-A, partial successor of S2904(2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R05.md`): Correct. $\varpi^4c_a(\tau_a-\tau_b)\in R^A$ and valuation at most 2 give $\varpi^6c_a\in R$; then $\varpi^6t\in L_S(V)$. Three lines, hypothesis explicit. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
