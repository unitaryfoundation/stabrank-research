---
id: S38332
aliases: [S38332]
kind: theorem
title: random-bra count - every decomposition of W_m (x) Psi has K >= (1 - 40/m) chi(Psi) + (1/12) sum_t 2^(-r_t) over terms with r_t < m (r_t = entanglement with the W block); products give K >= (6/5)(1 - 40/m) chi(Psi); a gain below 1 + delta forces almost all terms to be entangled with the new block
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38331]
assumes: []
concludes: []
related: [S38330, S38334, S38335, S38016, S38017, S37700, S37384, S35821]
proofs: [attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md]
referees: [attacks/round58-tower-growth/08-referee-03.md]
superseded_by:
tags: [W-state, W-tower, increment-law, slice, entanglement, kill, lower-bound]
lean:
statement_sha: 6a999101c9c172c8
---

## Statement

Let $\Psi\ne0$ be a vector on a qubit set $R$, $C$ a disjoint block of $m\ge1$ qubits, and $T$ a finite set of stabilizer states on $C\cup R$ whose span contains $W_m\otimes\Psi$, with $K=|T|$. With $r_t$ and $p_t$ as in [[S38331]],
$$K\ \ge\ \Big(1-\frac{40}m\Big)\chi(\Psi)+\sum_{t\in T}p_t\ \ge\ \Big(1-\frac{40}m\Big)\chi(\Psi)+\frac1{12}\sum_{t\in T:\,r_t<m}2^{-r_t},$$
and some stabilizer state $\sigma$ on $C$ with $\langle\sigma|W_m\rangle\ne0$ satisfies $|\{t\in T:\langle\sigma|_Ct=0\}|\ge\sum_tp_t-\frac{40}mK$. In particular: (a) if every $t\in T$ is a product across $C|R$, then $K\ge\frac65(1-\frac{40}m)\chi(\Psi)$; (b) if $K<(1+\delta)\chi(\Psi)$, then $\frac1K\sum_{t\in T}2^{-r_t}\le12(\delta+\frac{40}m)+2^{-m}$, so at most a $12\cdot2^\rho(\delta+\frac{40}m)$ fraction of the terms has $r_t\le\rho$ (for $\rho<m$).

## Description

Generalized slice count: for every stabilizer bra $\sigma$ on $C$ with $\langle\sigma|W_m\rangle\ne0$, $\langle\sigma|W_m\rangle\Psi=\sum_tc_t\langle\sigma|_Ct$ with each nonzero $\langle\sigma|_Ct$ a stabilizer state, so at least $\chi(\Psi)$ terms survive (the slice count is $\sigma=|e_i\rangle$). Averaging over a uniform $\sigma$ and [[S38331]](iii) give $\sum_t(1-p_t)\ge(1-\frac{40}m)\chi(\Psi)$. A product term is killed by a constant fraction of all bras although no single Pauli fixes many products, which the cluster and R5 machinery ([[S37384]], [[S35821]], [[S38016]]) cannot exploit; this gives a constant-factor increment law for product decompositions, uniform in $\Psi$, uncapped. An entangled term is killed with probability $\asymp2^{-r_t}$, so a stagnating step of the W tower (gain $<1+\delta$) must consist, for every block $C$, almost entirely of terms of entanglement $\ge\log_2\frac1\delta-O(1)$ with $C$: twisted terms in the language of [[S38016]], with nontrivial twists on almost every term. Check: in $\chi(T^{\otimes2})=\chi(T)=2$ both terms are maximally entangled across the cut, as the bound forces. Sharp for decomposition-independent bra families ([[S38334]]); what remains is [[S38335]].

## Evidence

`attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md` §1.3 (Theorem RB, Corollaries RB1, RB2, checks).

## History

- 2026-11-23 created in round 58 by line 03.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/08-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
