---
id: S36990
aliases: [S36990]
kind: proposition
title: LNP0 for four terms - a profile-minimal optimal decomposition with at most four terms never has a top term inside the zero set of its sum; every instance of the 4-term padding template is excluded
status: proved
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36474, S36991]
assumes: []
concludes: []
related: [S36863, S36864, S36865, S36860, S36862, S36476, S36822]
proofs: [attacks/round55-beyond-linear/16-referee-12.md]
referees: []
superseded_by:
tags: [padding, local, exact-values, W-state, second-layer]
lean:
statement_sha: 0f4c8deeb73c88c7
---

## Statement

Let $h$ be a nonzero vector on $n$ qubits and $S$ a set of pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ and $\sum_{u\in S}c_uu=h$, such that $|S|=\chi(h)$ and the vector $(n_D)_D$, $n_D=\#\{u\in S:\dim A_u=D\}$, read from the largest $D$ down, is lexicographically minimal among all such sets. If $|S|\le4$, then no $t\in S$ with $\dim A_t=\max_{u\in S}\dim A_u$ satisfies $h(x)=0$ for all $x\in A_t$. Consequently, in every optimal decomposition $T$ of any vector with lexicographically minimal profile, a term $t$ of maximal dimension is never cancelled on $A_t$ by three or fewer other terms of $T$.

## Description

The case $r_0=3$ of LNP$_0$ (S36863), hence (S36864, direct part) NP (S36476) and NP$^{\rm B}$ (S36822) at $r_0=3$ with threshold $0$; it raises the bound $r\ge3$ of S36474 to $r\ge4$ for profile-minimal decompositions. Proof: by S36474 the three other terms meet $A_t$; by the overhang move of S36991(d) the excess vector is $(|J_0|,|J_1|,|J_2|)=(0,1,2)$; covering $A_t$ by the faces $F_j=A_t\cap A_{u_j}$ forces $F_1$ to be a hyperplane of $A_t$ and $F_2,F_3$ the two cosets of one $U$ of codimension 2 partitioning the rest, with all supports of dimension $d=\dim A_t$ and constant relative phases on the faces. Normalizing $t=\mathbf 1_{A_t}$ by a diagonal Clifford, the sum $h$ (supported off $A_t$) is eight pieces, each $-1$ times a $\mu_4$-constant times an affine character on a coset of $U$. Pairing lemma: two such pieces sum to one stabilizer state (on the union of two cosets, a flat of dimension $\dim U+1$, or on one coset or half-coset). So $h$ has a decomposition with at most four terms, all of dimension $\le d-1$: if $\chi(h)\le3$ the set $S$ is not optimal, and if $\chi(h)=4$ it is not profile-minimal. This covers every instance of the template of S36474(d), with arbitrary $\mathbb Z_4$-phases and arbitrary linear data, so it settles the complex and degenerate cases left open by S36865. The first open size is five terms; in the subcase of four parallel codimension-2 faces the pairing gives only $r+2$ terms. Not norm-based. Does not touch the linear-regime question.

## Evidence

`attacks/round55-beyond-linear/16-referee-12.md`, Section 1.4 (Lemma P, Proposition P).

## History

- 2026-11-22 created in round 55 by the referee of line 12.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
