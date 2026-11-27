---
id: S32801
aliases: [S32801]
kind: lemma
title: anatomy of a term with Schmidt rank 4 across L | R at a = 3 - translation map of the slices; every such term is k-aligned for some k or L-classical
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373]
related: [S32800, S32802, S0367]
proofs: [attacks/round52-first-rungs/01-lambda3-entangled.md]
referees: [attacks/round52-first-rungs/06-referee-01.md]
superseded_by:
tags: [W-state, structure, entangled-terms, slice-and-lift]
lean:
statement_sha: 55bc95d4ff3ed264
---

## Statement

Let $s$ be a stabilizer state on $L\cup R$, $L=\{1,2,3\}$, with $Z_Ls=-s$ and reduced state of rank $4$ on $L$, and write $s=\sum_{x\in P}|x\rangle\otimes s_x$ with $P=\{e_1,e_2,e_3,111\}$. Then all four slices $s_x$ are nonzero, their supports are translates $A_x=A+\bar a(x)$ of one affine flat $A\subseteq\mathbb F_2^{|R|}$ by an affine map $\bar a$ from $P$ to $\mathbb F_2^{|R|}/\operatorname{dir}A$, and exactly one of the following holds: (Z) all $A_x$ coincide; (M) $A_{e_k}=A_{111}\ne A_{e_i}=A_{e_j}$ for one $k$, $\{i,j,k\}=L$; (X) the $A_x$ are pairwise disjoint, and then every column $(\mathbb 1\otimes\langle y|)s$ is a multiple of a basis state $|x(y)\rangle$ with $y\mapsto x(y)$ affine on the $R$-support. Whenever $A_x=A_{x'}$, $s_{x'}=\theta Z^ws_x$ with $\theta\in\{\pm1,\pm i\}$ and $w$ a $Z$-type string on $R$.

## Description

Lemma 3 and Corollary 3' of the route file. The support of $s$ is an affine subspace whose fibres over the four points of $P$ are the slice supports; the quotient of its direction space by the directions inside one slice is the graph of a linear map from $\operatorname{dir}P$, whose kernel has order $4$, $2$ or $1$ (classes Z, M, X). Same support forces a $Z$-type relation because a Lagrangian element moving $x$ to $x'$ can be stripped of its $X$-part on $R$. In compressed form (CNOT circuit on $L$), class Z is a CZ-type coupling of the two remaining $L$-qubits to parities of $R$ applied to a product, class X a CNOT-type coupling. Terms of class Z or M are $k$-aligned for some $k$ (the slices at $e_k$ and $111$ share a support); terms of class X are $L$-classical. This is what [[S32802]] charges.

## Evidence

`attacks/round52-first-rungs/01-lambda3-entangled.md`, Section 1.5.

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
