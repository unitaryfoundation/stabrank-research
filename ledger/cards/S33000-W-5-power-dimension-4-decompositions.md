---
id: S33000
aliases: [S33000]
kind: theorem
title: W_(5^H) has optimal decompositions with all terms but one of support dimension 4, so W-stability needs w >= 4
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33001]
assumes: []
concludes: []
related: [S32865, S32869, S33037]
proofs: [attacks/round52-first-rungs/09-w-stability-proof.md]
referees: [attacks/round52-first-rungs/22-referee-09.md]
superseded_by:
tags: [W-state, structure, stability, construction, calibration]
lean:
statement_sha: 3ec9f3e07131a6f9
---

## Statement

For every $H\ge1$ the state $W_{5^H}$ has a decomposition into $\frac{5^H+1}2=\chi(W_{5^H})$ stabilizer states of which $\frac{5^H-1}2$ have support an affine subspace of dimension exactly $4$ and one is a computational basis state, and $W_{5^H+1}$ has a decomposition into $\frac{5^H+1}2=\chi(W_{5^H+1})$ stabilizer states of which $\frac{5^H-1}2$ have support dimension $4$ and one has support dimension $1$. Consequently the conjectures [[S32865]] (for every $K\ge0$) and [[S32869]] (for every $\epsilon>0$) are false for every $w\le3$.

## Description

Theorem B ([[S33001]]) applied to the $(5,1,4)$-gadget $\frac12\mathbf 1_{O_5}(1+(-1)^{e_2})=\mathbf 1_{E_5}+\delta_{11111}$, $e_2(x)=\sum_{k<l}x_kx_l$. This holds because $\binom{|x|}2$ is even at $|x|=1,5$ and odd at $|x|=3$. Level $1$ treats blocks of five coordinates and exports the all-ones point of each block. Level $2$ applies the same gadget, through a CNOT circuit, to five exported points, and so on; the last exported point is the one low-dimensional term. Smallest case: $W_6=\frac12\mathbf 1_{O_5\times0}+\frac12(-1)^{e_2}\mathbf 1_{O_5\times0}+(\delta_{000001}-\delta_{111110})$, dimensions $4,4,1$.

The cards S32865 and S32869 calibrate $w\ge3$ from the $W_4$-blocks; this raises it to $w\ge4$. The family still satisfies both conjectures with $w=4$. It also satisfies the weighted form WS ([[S33037]]) in the computational basis, with $\sum2^{-\dim}\approx m/32$. Higher-level terms are nonconstant in up to all $m$ coordinates while keeping dimension $4$.

## Evidence

`attacks/round52-first-rungs/09-w-stability-proof.md`, Section 1.2 (Theorem A).

## History

- 2026-11-21 created in round 52 by line 09.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/22-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
