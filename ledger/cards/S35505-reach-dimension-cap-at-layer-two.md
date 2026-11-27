---
id: S35505
aliases: [S35505]
kind: proposition
title: cap of the reach and dimension method at layer 3 - chi(D^(n-1)_2) copies of the odd hyperplane satisfy every reach, pair-link, block-count, dimension and junk-count inequality for delta_(n,3)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S33286, S34132, S34733, S35500, S35501, S35503]
assumes: []
concludes: []
related: [S35357, S35358, S33281, S33300]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [Dicke, third-layer, barrier, mod-4, dimension]
lean:
statement_sha: ab33a424213a7391
---

## Statement

Let $n$ be large and $K\ge\max(\chi(D^{n-1}_2),\lceil n/2\rceil)$. The multiset $T^*$ of $K$ copies of the flat $\mathrm{Odd}=\{x:|x|\text{ odd}\}$ (dimension $n-1$, every coordinate active, every block pattern realised, $|\mathrm{Odd}\cap E|<2^{n-1}$ points of $E=\{|x|\equiv3\ (4),|x|\ge7\}$) satisfies each of the following inequalities that hold for every decomposition $T$ of $\delta_{n,3}$: the reach inequality $\sum_s|\mathrm{act}(s)|\ge n\chi(D^{n-1}_2)$ ([[S33286]]); the pair-link inequality $\sum_sN_2(s)\ge\frac32\binom n3$; the block counts and dimension reach of [[S35500]]; the junk budgets of [[S34733]] and [[S35501]]; and the component inequality of [[S35503]] with $T^*$ as one component.

## Description

$T^*$ is not a decomposition, but it is one up to junk: $\delta_{n,3}=\frac12(\mathbf 1_{\mathrm{Odd}}+iS^{\otimes n}\mathbf 1_{\mathrm{Odd}})-\mathbf 1_E$ ([[S34132]]). So any argument that uses only the support flats of the terms and the number of junk points on them (links of every order, activity, dimension, junk counts, component sizes) proves at most $\max(\chi(D^{n-1}_2),\lceil n/2\rceil)$ at layer 3, the layer-2 value. A superlinear bound for $\chi(D^n_3)$ must use the exact cancellation of the junk of high-dimensional terms on $E$ (coefficients and phases), which the degree arguments [[S34550]], [[S34552]] do but which one small term on the flat defeats. Compare the deletion-certificate cap S35357 and the single-slice cap S35358 of line 04.

Proof: arithmetic. Reach $Kn\ge n\chi(D^{n-1}_2)$; pair links $K\binom n2\ge\frac32\binom n3$ for $K\ge\frac{n-2}2$; block counts $Km_1m_2\ge m_1m_2\lceil m_3/2\rceil$; dimension reach $K(n+1)^2\ge\frac49\binom n3$ for $K\ge\frac n{13}$; junk budgets with $\log_2(1+|E|)\le n-1$ for $K\ge\frac n{26}$ and $n$ large; component inequality for $K\ge\frac n{15}$.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.6 (Proposition 1.7).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
