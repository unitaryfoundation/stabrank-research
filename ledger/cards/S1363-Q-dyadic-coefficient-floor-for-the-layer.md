---
id: S1363
aliases: [S1363]
kind: question
title: are cheap e_min-attaining decompositions of 1_{Lambda_k} dyadic, and do they obey a coefficient floor min |b_l| >= 2^(-o(n^(1-2/k)))?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S1361]
assumes: []
concludes: []
related: [S0620, S0623, S0624, S0663, S0726, S1362]
proofs: []
referees: [attacks/round29-depth/39-referee-38.md]
superseded_by:
tags: [question, archimedean, 2-adic, Dicke, target-specific, round29]
lean:
statement_sha: 7845ba184da77c96
---

## Statement

Fix $k\ge3$ and $\epsilon>0$. (a) Does every stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$ have a basis attaining $e^{\min}(V,\mathbf 1_{\Lambda_k})$ in which every coefficient of $\mathbf 1_{\Lambda_k}$ lies in $\{0\}\cup\mu_4(1+i)^{\mathbb Z}$? (b) Is there, for all large $n$ and every such $V$ with $\dim V\le n^{2+\epsilon}$, a basis in which every nonzero coefficient $b_l$ of $\mathbf 1_{\Lambda_k}$ satisfies $|b_l|^2\ge2^{-E_n}\mathrm{Odd}(b_l)$ with $E_n=o(n^{1-2/k-\epsilon/k})$ ($\mathrm{Odd}$ as in [[S1361]])?

## Description

(b) is literally $e^{\min}(V,\mathbf 1_{\Lambda_k})\le E_n$ rewritten by the product formula ([[S1361]]). By [[S0620]] every $V\ni\mathbf 1_{\Lambda_k}$ with $\dim V\le n^{2+\epsilon}$ has $e^{\min}=\Omega(n^{1-2/k-\epsilon/k})$, so (b) can hold only vacuously: (b) is *equivalent* to $\chi(D^n_k)>n^{2+\epsilon}$ for all large $n$, which would give the goal through [[S0623]]. So (b) is the layer-$k$ goal restated, not a separate lever; the content of the card is (a) and the archimedean form. Under (a) it becomes the purely archimedean **coefficient floor** $\min_l|b_l|\ge2^{-E_n/2}$. Every archimedean lower bound on record is pointwise ([[S1362]]) or on $\|b\|_2$ ([[S0348]]), never on the minimum coefficient, so neither part is approached by known tools. The floor fails for general targets: the two-strand chains ([[S0663]]) are dyadic with $\min|b|=2^{-(M+2)/4}$ at $M=4L+2$; so (b) is target-specific, the archimedean face of the lever of route 07. Known data for (a): all exponent-$2$ divisors of the layer witnesses at $n\le10$ sit on sieve pairs with coefficients $\pm\frac12$ ([[S0726]]); whether all witness coefficients are dyadic was not checked by route 38. Deep non-dyadic coefficients exist in general bases (route 38 file 1.4).

## Evidence

`attacks/round29-depth/38-hybrid-archimedean.md` Sections 3.3, 3.4.

## History

- 2026-10-10 created in round 29 by route 38.
- 2026-10-10 checked by round 29 route 39 (`attacks/round29-depth/39-referee-38.md` §S1363): well posed after fixes. Statement: quantifier added (old "Fix $k\ge3$. (a)", new "Fix $k\ge3$ and $\epsilon>0$. (a)"). Description: (b) is equivalent to the layer-$k$ bound $\chi(D^n_k)>n^{2+\epsilon}$ (vacuous by [[S0620]]), "contradicts S0620 and gives" replaced by "would give the goal through [[S0623]]"; chain claim ($\{0\}\cup\{\pm2^{-j}\}$ coordinates, $\min|b|=2^{-(M+2)/4}$, every basis of depth $\ge2L+2$ by [[S0663]]) confirmed from `03-catch-up.md` Step 2. S0004 added to `uses`, S0623 to `related`. Status stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
