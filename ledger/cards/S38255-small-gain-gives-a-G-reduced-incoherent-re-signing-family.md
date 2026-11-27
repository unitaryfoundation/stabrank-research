---
id: S38255
aliases: [S38255]
kind: theorem
title: a small gain chi(W_m (x) Psi) < (1+delta) chi(Psi) gives a G-reduced, 5 delta chi(Psi)-incoherent re-signing family of width m for Psi with fewer than (1+delta) chi(Psi) members
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38016, S38251]
assumes: []
concludes: []
related: [S38190, S38254, S38256, S38257]
proofs: [attacks/round58-tower-growth/01-near-full-rigidity.md]
referees: [attacks/round58-tower-growth/05-referee-01.md]
superseded_by:
tags: [W-state, tower, twist, re-signing, incoherence, reduction]
lean:
statement_sha: 36e202f892a57899
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $C$ a disjoint block of $m\ge3$ qubits, and $\mathcal G_\Psi$ the group of Pauli operators $Q$ on $R$ with $Q\Psi\parallel\Psi$. A *re-signing family of width $m$* for $\Psi$ is a finite set $T$ of stabilizer states on $C\cup R$ with coefficients $c_t$ such that $\langle e_i|_C\sum_{t\in T}c_tt=\Psi$ for every $i\in C$; it is *$\mathcal G$-reduced* if every $t\in T$ is an eigenvector of $I_C\otimes Q$ for every $Q\in\mathcal G_\Psi$, and *$\gamma$-incoherent* if for all $j\ne k\in C$ and every Pauli $Q$ on $R$, $|\{t\in T:\ \langle e_j|_Ct\ne0\ne\langle e_k|_Ct,\ \langle e_k|_Ct\parallel Q\langle e_j|_Ct\}|\le\gamma$. If $\delta>0$ and $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$, then $\Psi$ has a $\mathcal G$-reduced, $5\delta\chi(\Psi)$-incoherent re-signing family of width $m$ with fewer than $(1+\delta)\chi(\Psi)$ members (which is in fact a decomposition of $W_m\otimes\Psi$).

## Description

Proof. $\mathcal G_\Psi$ is abelian (anticommuting symmetries would force $\Psi=0$); take Hermitian generators $Q_b$ with $Q_b\Psi=\lambda_b\Psi$ and $\Pi=\prod_b\frac12(I+\lambda_bQ_b)$. For an optimal $T$ of $W_m\otimes\Psi$, the nonzero $(I_C\otimes\Pi)t$ are stabilizer states, still decompose $W_m\otimes\Psi$ (which $I\otimes\Pi$ fixes), and number exactly $\chi(W_m\otimes\Psi)$. Incoherence is S38251(d) with $\Delta<\delta\chi(\Psi)$.

Meaning: the only thing a counterexample to TG$'$ (S38190) at $(m,j)$ needs is such a family for $\Psi=W_m^{\otimes j}$ in the window; the open statement that excludes it is S38256, and S38257 is the reduction. Slices of every member share one frame (S38016(a)), so the $m$ slice decompositions are near-optimal termwise Pauli re-signings of one another, incoherently. $\mathcal G$-reduction removes the free re-signings by global Pauli symmetries; for $W_m^{\otimes j}$, $\mathcal G_\Psi$ is generated (up to phases) by the block parities $Z^{\otimes m}$, $2^j$ elements.

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §2.1 (Theorem R).

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
