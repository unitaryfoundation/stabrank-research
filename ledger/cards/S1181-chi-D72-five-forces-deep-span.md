---
id: S1181
aliases: [S1181]
kind: theorem
title: if chi(D^7_2) = 5 then e_min(1_{Lambda_2}) >= 3 on 7 qubits and every rank-attaining span has a_max >= 3 with four basis terms in the top three levels; so e_min = 2 at (7,2) iff chi(D^7_2) = 6
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0328, S0371, S0767, S1180, S4200, S4220]
related: [S0727, S0726, S0421, S0392, S1182]
proofs: [attacks/round29-depth/29-chi-D72.md]
referees: [attacks/round29-depth/42-referee-29.md]
superseded_by:
tags: [Dicke, 2-adic, exchange, exact-values]
lean:
statement_sha: c524ab20e3c6a7e2
---

## Statement

Let $t=\mathbf 1_{\Lambda_2}$ on $\mathbb F_2^7$. If $\chi(D^7_2)=5$, then every rank-attaining span $V\ni t$ has $e^{\min}(V,t)\ge3$ and $a_{\max}(V)\ge3$, and in every lattice-maximal stabilizer basis of $V$ at least four of the five terms have level $\le2$ and span a subspace $V'$ with $a_{\max}(V')\ge3$. Hence $e^{\min}(t)=2$ if and only if $\chi(D^7_2)=6$.

## Description

By [[S1180]] no decomposition with at most five terms has depth $2$, and by [[S0767]] none has depth $\le1$, so every stabilizer basis of a 5-dimensional $V\ni t$ presents $t$ with depth $\ge3$; by [[S0101]] some basis presents it with depth $e^{\min}(V,t)$, and $\varpi^{a_{\max}(V)}L_V\subseteq L_S(V)$ gives $e^{\min}\le a_{\max}$. For a lattice-maximal basis with depth $e$ and $Y$ the terms of level $\le2$, $\varpi^{e-3}\sum_Yc_js_j=\varpi^{e-3}t-(\text{an element of }L_B)$ is integral of depth exactly $3$ in the lattice-maximal basis $Y$ of $\mathrm{span}\,Y$, so $a_{\max}(\mathrm{span}\,Y)\ge3$ and $|Y|\ge4$ by [[S0183]]. The converse direction is [[S0767]] ($e^{\min}=2$ if $\chi=6$). So the open cell $(7,2)$ is now a statement about deep spans: a rank-5 decomposition would be the first layer cell with exchange depth above $2$ (compare the question [[S0727]] and route 06's table [[S0726]]), and an exclusion only has to handle 5-dimensional stabilizer-spanned spaces on six effective qubits whose lattice exponent is at least $3$.

## Evidence

`attacks/round29-depth/29-chi-D72.md`, Lemmas 2.3, 2.5 and Section 6. The iff uses $5\le\chi(D^7_2)\le6$ ([[S0328]], [[S0371]]). Referee: `attacks/round29-depth/42-referee-29.md` section (c).

## History

- 2026-10-10 created in round 29 by route 29.
- 2026-10-10 refereed Correct after fixes by round 29 route 42 (`attacks/round29-depth/42-referee-29.md`): every step re-derived (depth $\ge3$ in every basis, $e^{\min}\le a_{\max}$, the sub-span $Y$ of levels $\le2$ is integral of depth exactly 3 in a lattice-maximal basis, $|Y|\ge4$ by [[S0183]]). Fix: [[S0328]] and [[S0371]] added to `uses` (S0371 moved from `related`). [[S0767]] is refereed but not yet in the ledger: add this card with or after it. Statement unchanged. Status set to refereed.
- 2026-10-30 Round 36: uses only depth, levels and the homogeneous relations of the normal form, standing in S4200. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Edge S0183 re-pointed to S4220: $|Y|\ge4$ uses only $a_{\max}\le2$ in dimension at most 3; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
