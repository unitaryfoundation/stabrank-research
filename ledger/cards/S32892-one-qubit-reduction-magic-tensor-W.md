---
id: S32892
aliases: [S32892]
kind: theorem
title: one-qubit reduction - gamma(3,b) >= chi((|0> + 2|1>) tensor W_b); this rank has a slope in [1/2, lambda(3)] and is at most 2l + ceil(l/2) at b = 3l
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0030, S0301, S0319, S0350]
related: [S0363, S0368, S32893]
proofs: [attacks/round52-first-rungs/04-adversary.md]
referees: [attacks/round52-first-rungs/08-referee-04.md]
superseded_by:
tags: [W-state, lower-bound, reduction]
lean:
statement_sha: 6a554207f399415a
---

## Statement

Let $\kappa(b)=\chi\bigl((|0\rangle+2|1\rangle)\otimes W_b\bigr)$. Then $\frac12(\mathbb 1+X_1X_2)\psi_{3,b}=V\bigl((|0\rangle+|1\rangle)\otimes\tfrac12(|0\rangle+2|1\rangle)\otimes|1\rangle\bigr)\otimes W_b$ with $V=\mathrm{CNOT}_{1\to2}\mathrm{CNOT}_{2\to3}$ on $L$, so $\gamma(3,b)\ge\kappa(b)$ for all $b\ge1$. Moreover $\kappa$ is nondecreasing and subadditive in $b$, the limit $\kappa_\infty=\lim_b\kappa(b)/b$ exists, $\frac12\le\kappa_\infty\le\lambda(3)$, and $\kappa(3l)\le2l+\lceil l/2\rceil$, by
$$(|0\rangle+2|1\rangle)\otimes W_{3l}=\sum_{j=1}^{l}\bigl((|0\rangle+|1\rangle)\otimes u_{B_j}+|1\rangle\otimes w_{B_j}\bigr)-|0\rangle\otimes\sum_{j=1}^{l}|f_{B_j}\rangle$$
with $u_B,w_B,f_B$ as in [[S0319]].

## Description

A Pauli projector of type (L) maps $W_3$ to a product of stabilizer states and the single non-stabilizer qubit $|0\rangle+2|1\rangle$, so the projected target is "one magic qubit next to $W_b$" and its rank is a lower bound for $\gamma(3,b)$. Therefore $\kappa_\infty>\frac12$ ([[S32893]]) implies $\lambda(3)>\frac12$ (R1 of round 52), and hence $\liminf_n\chi(D^n_2)/n>\frac12$ via [[S0320]]. The reduced problem has the same anatomy: in a decomposition with $\lceil b/2\rceil+k$ terms at most $6k$ terms are products across the magic qubit (each of the six stabilizer bras on that qubit gives a decomposition of $W_b$ and kills exactly the product terms orthogonal to it), and the projection sends Schmidt-rank-4 terms of $\psi_{3,b}$ to entangled terms. The displayed identity is the image of the block decomposition. Upper bounds on $\kappa$ do not bound $\gamma$; an upper bound $\kappa(b)\le b/2+o(b)$ would only show this route is empty. No construction below $\frac56b$ is known.

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.4 (Proposition 8 and the structure paragraph); the projection computed step by step ($\Pi\delta_L=|e_1\rangle+|e_2\rangle+\frac12|e_3\rangle+\frac12|111\rangle$, then two CNOTs).

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
