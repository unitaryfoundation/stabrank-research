---
id: S1143
aliases: [S1143]
kind: theorem
title: the deep layer constant equals the layer constant - lim f_e(n)/C(n,k) = c*_k for every fixed e; a depth-specific lower bound is never easier than c*_k > 0
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S0309, S0314, S1142]
related: [S0338, S0351, S0352, S0620, S0624, S0740, S0630, S0727]
proofs: [attacks/round29-depth/27-cheap-deep-layers.md]
referees: [attacks/round29-depth/33-referee-27.md]
superseded_by:
tags: [Dicke, layer-constant, 2-adic, exchange, reduction, general-k]
lean:
statement_sha: 1e6e1d973c2f1614
---

## Statement

With $f^{(k)}_e(n)$ as in [[S1142]], for every $k\ge2$ and every fixed $e\ge0$,
$$\lim_{n\to\infty}\frac{f^{(k)}_e(n)}{\binom nk}=c^*_k .$$
Moreover, for $k=2$ and $n\ge6$, $\chi(D^n_2)\le f^{(2)}_4(n)\le\chi(D^n_2)+n/2+8$. So the statement "every decomposition of $\mathbf 1_{\Lambda_2}$ whose span has $e^{\min}\ge4$ has at least $Cn^2$ pieces, for all large $n$" holds for some $C>0$ if and only if $c^*_2>0$.

## Description

$f^{(k)}_e\ge f^{(k)}_0=\chi(D^n_k)$ trivially, and [[S1142]] gives $f^{(k)}_e(n)\le\chi(D^n_k)+O_k(n^{k-1})+2e+O(1)$ once $n$ is large enough for the gadget (even $e$; an odd $e$ is covered by $e+1$). Divide by $\binom nk$ and use the existence of $c^*_k=\lim\chi(D^n_k)/\binom nk$ ([[S0309]]). This answers in the negative the hope that depth itself costs pieces. Any proof that deep decompositions of a layer are expensive proves $c^*_k>0$, which is [[S0338]] at $k=2$, [[S0351]] at $k=3$, and implies the goal for $k\ge3$ ([[S0352]]). Together with [[S0620]] (cheap spans are deep), depth is a necessary symptom of cheapness but never a cost. For the exchange route this means a depth bound has to come from optimality or the target ([[S0727]], [[S0630]]), not from counting pieces against depth.

## Evidence

- Route file Section 3, Corollary 3.4 and Remark 3.5.

## History

- 2026-10-10 created in round 29 by route 27.
- 2026-10-10 refereed Correct by round 29 route 33 (`attacks/round29-depth/33-referee-27.md`, S1143): definition of $f_e$ (minimum over spans, so any deep decomposition has $\ge f_e$ pieces), the limit for every fixed $e$ (odd and small $e$ by monotonicity), the $k=2$ inequality, and both directions of the equivalence with $c^*_2>0$ re-derived. The statement concerns near-optimal spans only; rank-attaining forms ([[S0624]], [[S0727]]) are untouched. `related` + S0624. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
