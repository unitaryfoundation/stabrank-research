---
id: S45265
aliases: [S45265]
kind: theorem
title: zero sets of hitting families have polynomial product fidelity - the complement Z of c pairwise disjoint subcubes has a subcube A with |A| > |Z|/(4c^2) and zero density at least 1/(4c), so the uniform state on Z has overlap squared above 1/(64 c^4) with a product stabilizer state
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: [S0001, S0040, S45264]
assumes: []
concludes: []
related: [S45263, S45262, S45266, S45267, S42120, S43742, S43822]
proofs: [attacks/auto-S43742-tree-lists/README.md#05-product-fidelity]
referees: [attacks/auto-S43742-tree-lists/referees.md#12-referee-s45265]
superseded_by:
tags: [fidelity, product-list, hitting-family, laminar, fourier, block-product, NORM-BASED]
lean:
statement_sha: dbd619ecc99c7494
---

## Statement

A subcube of $\mathbb F_2^n$ is $A=\{y:y_j=a_j\text{ for }j\in R\}$, with fixed set $R$, and $\phi_A=|A|^{-1/2}1_A\in(\mathbb C^2)^{\otimes n}$, a product stabilizer state. Let $c\ge1$, let $T_1,\dots,T_c$ be pairwise disjoint subcubes of $\mathbb F_2^n$ with fixed sets $R_1,\dots,R_c$, suppose $Z=\mathbb F_2^n\setminus\bigcup_iT_i$ is nonempty, and let $v_Z=|Z|^{-1/2}1_Z$.

1. Let $\delta_i$ be the largest value of $|Z\cap A|/|A|$ over the subcubes $A$ with fixed set $R_i$. Then $\sum_{i=1}^c\delta_i\ge1$.
2. There is a subcube $A$, equal to $\mathbb F_2^n$ or with fixed set $R_i$ for some $i$, such that $|A|>|Z|/(4c^2)$ and $|Z\cap A|\ge|A|/(4c)$. Consequently
$$|\langle\phi_A,v_Z\rangle|^2=\frac{|Z\cap A|^2}{|A|\,|Z|}>\frac1{64c^4},$$
and the stabilizer fidelity of [[S0040]] satisfies $F(v_Z)>1/(64c^4)$.

## Description

$Z$ is the solution set of a hitting formula with $c$ clauses. The theorem says that such a set always has a piece that is dense in a subcube of volume comparable to $|Z|$, at polynomial loss; the subcube is a translate of one of the tiles. It holds in every restriction to a subcube, since restrictions of hitting families are hitting families. So the fidelity half of question HIT ([[S45263]]) is true: a counterexample to polynomial extent cannot be certified by $\xi\ge1/F$.

Proof (section `05-product-fidelity` of the round README). $1_Z=1-\sum1_{T_i}$ lies in $\sum_iJ_{R_i}$, so by [[S45264]] some $\|P_{R_i}1_Z\|^2\ge|Z|/c$; and $\|P_{R_i}1_Z\|^2=|T_i|^{-1}\sum_AN_A^2\le|T_i|^{-1}|Z|\max_AN_A$ with $N_A=|Z\cap A|$, because $1_Z\ge0$. That is part 1. For part 2 the tiles of size at most $|Z|/(4c^2)$ are first added to $Z$ (they have total size at most $|Z|/(4c)$), the argument is run for the larger set, and the added points are removed by the triangle inequality in $\ell_2$.

Positivity is essential: for a general vector of the span of the list, [[S45264]] gives a large junta projection and no large coefficient. So this is not a fidelity bound for all vectors of a laminar span. In small cases the truth looks like $c^{-1}$: over all zero sets on at most 4 bits, with $c$ the least number of tiles, the largest $|\langle\phi_A,v_Z\rangle|^2$ is at least $\frac3{4c}$.

NORM-BASED.

## Evidence

`attacks/auto-S43742-tree-lists/README.md#05-product-fidelity`. Exact checks: `attacks/auto-S43742-tree-lists/check_fourier.py` (494 random families of disjoint subcubes, $n\le8$, and one explicit family on 7 bits), `attacks/auto-S43742-tree-lists/check_hitting.py` (all zero sets on $n\le4$ bits).

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162), status proved.
- 2026-12-03 refereed by a fresh-context referee (`12-referee-S45265`): Correct, no required fixes. With its own exact script it checked parts 1 and 2 on every family of pairwise disjoint subcubes with nonempty zero set for $n\le4$ (10,532,930 families at $n=4$); the least $\sum_i\delta_i$ is exactly $1$ and the least $c\max_A|\langle\phi_A,v_Z\rangle|^2$ is $\frac34$. Optional remarks applied to the proof (the number $c'\le c$ of large tiles; the restriction remark needs $Z\cap B\ne\emptyset$). Status refereed.
