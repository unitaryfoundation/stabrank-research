---
id: S1124
aliases: [S1124]
kind: question
title: Q - energy law at the second layer - is sum_l delta_l^2 <= C n^alpha M^(1+theta) with alpha + theta < 1 for some decomposition inside every optimal span of 1_{Lambda_2}
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S1121]
assumes: []
concludes: []
related: [S1123, S0634, S0630, S0103, S0426, S0562, S0663, S0664, S0763]
proofs: []
referees: [attacks/round29-depth/28-referee-26.md]
superseded_by:
tags: [Dicke, second-layer, 2-adic, depth, open]
lean:
statement_sha: ab8385975c80ef13
---

## Statement

Are there $C\ge1$ and $\alpha,\theta\ge0$ with $\alpha+\theta<1$ such that, for all large $n$, the span $V$ of every optimal decomposition of $\mathbf 1_{\Lambda_2}$ on $n$ qubits ($M=\dim V$) contains a decomposition $\mathbf 1_{\Lambda_2}=\sum_{l\le M'}b_l\tau_l\mathbf 1_{A_l}$ into $M'\le M$ stabilizer states with $\sum_l\max(0,-v_\varpi(b_l))^2\le Cn^\alpha M^{1+\theta}$?

## Description

This is the hypothesis of [[S1123]]. A yes gives a superlinear $\chi(D^n_2)$ (card [[S1125]]), the first exact superlinear Dicke bound. It is weaker than the max-depth law of [[S0634]] at $k=2$ ($e^{\min}\le Cn^aM^b$, $a+b<\frac12$): squared depth only has to be small on average.

The question is target-specific on purpose: the universal energy law is false. A two-strand chain ([[S0663]]) of dimension $M=4L+2$ has a target $t_L$ with $e^{\min}=2L+2$. So every decomposition of $t_L$ in that span has energy $\ge(M+2)^2/4$, and the presented basis (per-piece depths $2,4,\dots,2L$ on both strands, $2L+2$ on the two level-$0$ pieces) has energy $\sim M^3/12$. Hence no law with $\theta<1$ holds for all spans and targets ([[S0664]]: $A(M)\ge M/2-1$). What is asked is whether the layer $\mathbf 1_{\Lambda_2}$, inside its own optimal spans, avoids this.

Known values:
- Sieve towers and $V_4^{\otimes m}$: energy $\Theta(M\log^2M)$ for their deep targets in the presented basis.
- Every known witness at $n\le10$ has depth $\le2$, with exponent profile $[0^{M-1},2]$ for $n\le8$ and $[0^{M-2},2,2]$ at $(9,2)$, $(10,2)$; the exponents $2$ come from sieve pairs with coefficients $\pm\frac12$ ([[S0726]]).
- The only proved law is $\le M^3\log^2M$ ([[S0103]]). Two-strand chains show that for general targets the exponent $\theta=2$ can occur in a presented basis.

A no requires optimal spans in which more than $M^{2-\alpha'}$ units of squared depth are spread over the pieces. By [[S1121]] at $M\approx n$, this means either about $n$ pieces of depth $\sqrt n$ or a few of depth about $n$. Natural sub-questions:
- the number of pieces of depth $\ge\delta$ in the $e^{\min}$ basis, against the number of nonzero invariant factors (the $\mathbb F_2$ kernel of round 29 route 08's S0763(a), to be linked once that card enters the ledger);
- what the layer has that the sign-chain targets of [[S0562]], [[S0663]] lack (0/1 values, $S_n$ symmetry, rank attainment).

## Evidence

`attacks/round29-depth/26-second-layer-exact.md` Sections 2 and 4.

## History

- 2026-10-10 created in round 29 by route 26.
- 2026-10-10 checked by round 29 route 28 (`attacks/round29-depth/28-referee-26.md` §4, §5). The Statement is correct as a target-specific question. Description fixed before first build: the outdated "sign chains have $a_{\max}\le6$" is replaced by the two-strand-chain energy (S0663), and the S0726 bullet is corrected; `related`: S0631 (deprecated) replaced by S0630, += S0663, S0664. Status stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
