---
id: S32890
aliases: [S32890]
kind: proposition
title: sign twists D_B preserve gamma(3,b) and every input of S0367 but not T_E; the twisted block decomposition of psi^B_{3,3l} has 2l Schmidt-rank-4 terms, optimal at b = 6 with |T_E| = 4
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0319, S0323, S0326, S0363, S0367]
related: [S0368, S0364, S0366]
proofs: [attacks/round52-first-rungs/04-adversary.md]
referees: [attacks/round52-first-rungs/08-referee-04.md]
superseded_by:
tags: [W-state, structure, adversary]
lean:
statement_sha: 30e20246ef5ab7c3
---

## Statement

For $\mathsf B\in\mathbb F_2^{L\times R}$ ($L=\{1,2,3\}$, $|R|=b$) let $D_{\mathsf B}=\prod_{i\in L,\,j\in R}CZ_{ij}^{\mathsf B_{ij}}$ and $\psi^{\mathsf B}_{3,b}=D_{\mathsf B}\psi_{3,b}=\sum_{i,j}(-1)^{\mathsf B_{ij}}|e_i+f_j\rangle$. Then $\chi(\psi^{\mathsf B}_{3,b})=\gamma(3,b)$; $T\mapsto D_{\mathsf B}T$ is a bijection from decompositions of $\psi_{3,b}$ onto decompositions of $\psi^{\mathsf B}_{3,b}$ preserving size, optimality and $\mathcal D(3,b)$; and the inequality $49|T'|\ge51\lceil b/2\rceil-2|T'_E|$ of [[S0367]] holds for every decomposition $T'\subseteq\mathcal D(3,b)$ of $\psi^{\mathsf B}_{3,b}$. For $b=3l$, a partition of $R$ into triples $\{j_1,j_2,j_3\}$, and $\mathsf B^\star$ with rows $0$, $\sum_jf_{j_1}$, $\sum_jf_{j_2}$, the image under $D_{\mathsf B^\star}$ of the block decomposition of [[S0319]] is a decomposition of $\psi^{\mathsf B^\star}_{3,3l}$ with $2l+\lceil l/2\rceil$ terms, $2l$ of which have Schmidt rank $4$ across $L\mid R$ and lie in $T_E$; for $l=2$ it is optimal and has $|T_E|=4>b/2$.

## Description

Adversary result against [[S0368]]. Every input of [[S0367]] (row counts, the pigeonhole over $L$-local Pauli classes, the drop cap [[S0363]], membership in $\mathcal D(3,b)$) is the same for $\psi_{3,b}$ and for its $\pm1$ signings $\psi^{\mathsf B}$, which have the same rank; so a positive answer to [[S0368]] for any one $\psi^{\mathsf B}$ would give $\lambda(3)>\frac12$. But the classes $T_X$, $T_E$ (and Schmidt ranks) are not twist-invariant: the twisted block decomposition has $|T_E|=\frac23b$ at the best known size $\frac56b+O(1)$, and at $b=6$ it violates $|T_E|\le b/2$ at optimality. If the block decomposition is within $C$ of optimal for infinitely many $b=6l$, the robust form of [[S0368]] for $\psi^{\mathsf B^\star}$ is false. Hence a proof of [[S0368]] for $\psi_{3,b}$ must use the all-ones signing beyond the inputs of [[S0367]]. Also proved in the file (Proposition 5): no $L$-controlled Pauli operator fixing $\psi_{3,b}$ changes the class of a full-support term, so the twist trick produces no new decompositions of $\psi_{3,b}$ itself. Proof idea: $D_{\mathsf B}$ is a diagonal Clifford commuting with $Z_L$, $Z_R$, multiplying the slice at $p\in\{e_1,e_2,e_3,111\}$ by $Z^{\mathsf B^\top p}$; on each triple the four slices of the twisted $u\otimes u_B$ and $w\otimes w_B$ become four pairwise orthogonal sign patterns, written out and checked row by row.

## Evidence

`attacks/round52-first-rungs/04-adversary.md`, Section 1.2 (Propositions 2, 3, 5, Corollary 4), with the explicit slices of both twisted terms on each triple.

## History

- 2026-11-21 created in round 52 by line 04 (adversary).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
