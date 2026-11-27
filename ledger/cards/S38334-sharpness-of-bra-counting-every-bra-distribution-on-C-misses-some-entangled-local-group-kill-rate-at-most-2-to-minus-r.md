---
id: S38334
aliases: [S38334]
kind: proposition
title: sharpness of bra counting - for every distribution of stabilizer bras on C and every r there is a C-local group of a stabilizer state of entanglement r that is hit with probability below 2^(-r); the random-bra count S38332 is sharp up to the constant 12 among decomposition-independent bra families
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S38331]
assumes: []
concludes: []
related: [S38332, S38335]
proofs: [attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md]
referees: [attacks/round58-tower-growth/08-referee-03.md]
superseded_by:
tags: [barrier, Lagrangian, entanglement, kill, W-tower]
lean:
statement_sha: b6613f019461d745
---

## Statement

Let $C$ be a block of $m$ qubits, $\mathcal D$ any probability distribution on stabilizer states $\sigma$ of $C$ with unsigned groups $S_\sigma$, and $0\le r\le m$. There is an isotropic subspace $L$ of the $C$-Pauli space of dimension $m-r$ with $\Pr_{\sigma\sim\mathcal D}[S_\sigma\cap L\ne0]\le\frac{(2^m-1)(2^{m-r}-1)}{4^m-1}<2^{-r}$. For every qubit set $R$ with $|R|\ge r$ and every sign character on $L$, $L$ is the $C$-local group (with those signs) of a stabilizer state $t$ on $C\cup R$ of Schmidt rank $2^r$ across $C|R$; for such $t$, $\Pr_{\mathcal D}[\langle\sigma|_Ct=0]<2^{-r}$.

## Description

Average over a uniform isotropic $L$ of dimension $m-r$: it contains a fixed nonzero Pauli with probability $\frac{2^{m-r}-1}{4^m-1}$ (transitivity of the symplectic group), so $\mathbb E_L|(S\cap L)\setminus0|=(2^m-1)\frac{2^{m-r}-1}{4^m-1}$ for each Lagrangian $S$; pick $L$ below the mean. Realization: $r$ Bell pairs between $C$ and $R$ and $|0\rangle$ elsewhere, rotated by a Clifford on $C$ (transitive on isotropic subspaces with signs). Kill criterion from [[S38331]](i). Meaning: bras on the new block chosen independently of the decomposition kill an entangled term with probability $\lesssim2^{-r_t}$, so [[S38332]] is the full content of that method; any further gain needs a bra adapted to the decomposition, which is Conjecture [[S38335]]. Together with S38333, this caps the brief's "uncertainty on the new block" line at: products and low-entanglement terms closed, twisted terms of entanglement $\ge\log_2\frac1\delta$ untouched.

## Evidence

`attacks/round58-tower-growth/03-uncertainty-on-the-new-block.md` §1.5 (Proposition S).

## History

- 2026-11-23 created in round 58 by line 03.
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/08-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
