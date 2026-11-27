---
id: S33090
aliases: [S33090]
kind: theorem
title: Sylvester bound across a cut - the Schmidt ranks of the terms of any decomposition sum to at least chi(Col_A) + chi(Col_B) - SR(psi)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001]
related: [S0317, S0320, S33091, S32875]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: [attacks/round52-first-rungs/21-referee-12.md]
superseded_by:
tags: [lower-bound, technique, bipartition, Schmidt-rank]
lean:
statement_sha: d830bf373e122ae0
---

## Statement

Let $[n]=A\sqcup B$. For $\psi\in\mathbb C^{2^n}$ let $M_\psi$ be the matrix $M_\psi[x_A,x_B]=\psi(x_A,x_B)$, $\mathrm{SR}(\psi)=\operatorname{rank}M_\psi$, $\mathrm{Col}_A\psi$ the column space of $M_\psi$ and $\mathrm{Col}_B\psi$ the column space of $M_\psi^T$. For a subspace $\mathcal W$ let $\chi(\mathcal W)$ be the least number of stabilizer states whose span contains $\mathcal W$. Then for every finite set $T$ of stabilizer states with $\psi\in\operatorname{span}T$,
$$\sum_{s\in T}\mathrm{SR}(s)\ \ge\ \chi(\mathrm{Col}_A\psi)+\chi(\mathrm{Col}_B\psi)-\mathrm{SR}(\psi).$$

## Description

Proof: write $\psi=\sum c_ss$ with all $c_s\ne0$; for each term choose $\mathrm{SR}(s)$ columns of $M_s$ (restrictions of $s$ to $x_B=y$, stabilizer states) forming a basis of its column space, so $M_\psi=XY$ with inner dimension $R=\sum_s\mathrm{SR}(s)$; Sylvester's rank inequality gives $\mathrm{SR}(\psi)\ge\operatorname{rank}X+\operatorname{rank}Y-R$, and $\operatorname{rank}X=\dim\sum_s\mathrm{Col}(M_s)\ge\chi(\mathrm{Col}_A\psi)$ because that sum is spanned by stabilizer states and contains $\mathrm{Col}_A\psi$; likewise for the rows. For product decompositions it bounds the number of terms: e.g. every decomposition of $\alpha\otimes\beta$ into states that are products across $A|B$ has at least $\chi(\alpha)+\chi(\beta)-1$ terms. As an inequality for arbitrary targets it is sharp (a single stabilizer state of Schmidt rank $2^e$ gives equality), so entangled terms cannot be charged less in general. Applied to the second Dicke layer in [[S33091]].

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.1 (Theorem 1) and Section 2 item 1.

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/21-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
