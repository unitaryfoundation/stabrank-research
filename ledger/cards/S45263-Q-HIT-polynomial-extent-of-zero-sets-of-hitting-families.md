---
id: S45263
aliases: [S45263]
kind: question
title: Q HIT - is the extent of the uniform state on the zero set of c pairwise disjoint subcubes bounded by a polynomial in c, uniformly in n
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S43742-tree-lists
uses: [S0001, S2301]
assumes: []
concludes: []
related: [S45262, S45265, S45266, S45267, S45261, S42120, S43742, S43822, S44100, S44101]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, product-list, laminar, hitting-family, open, NORM-BASED]
lean:
statement_sha: acef01e55fe79767
---

## Statement

A subcube of $\mathbb F_2^n$ is a set $\{y:y_j=a_j\text{ for }j\in R\}$. Are there constants $A,C$ such that for every $n\ge0$, every $c\ge1$ and every set $T_1,\dots,T_c$ of pairwise disjoint subcubes of $\mathbb F_2^n$ whose complement $Z=\mathbb F_2^n\setminus\bigcup_iT_i$ is nonempty,
$$\xi\big(|Z|^{-1/2}1_Z\big)\le A\,c^C\,?$$
Here $\xi$ is the extent of [[S2301]] and $|Z|^{-1/2}1_Z$ is a unit vector of $(\mathbb C^2)^{\otimes n}$.

## Description

$Z$ is the solution set of a hitting formula with $c$ clauses (the complement is an unambiguous DNF with $c$ terms). By [[S45262]] a positive answer is equivalent to polynomial rank-extent for all laminar product lists over an alphabet $|0\rangle,|1\rangle,a_j$ (zero sets inside a subcube are the same question on fewer bits). A negative answer refutes [[S42120]], HF ([[S43742]]) and IN-SPAN ([[S43822]]) with product states; it would not touch the goal, which needs only HF$_{\rm qp}$ ([[S44101]]).

What is known.
- $\xi\le2^{O(\log^2c)}$ by [[S44100]]; $\xi\le(1+\sqrt c)^22^n/|Z|$; $\xi\le6(4c+1)$ when the subcubes are leaves of one decision tree ([[S45261]]).
- The fidelity obstruction is excluded: $|\langle\phi_A,v_Z\rangle|^2>1/(64c^4)$ for a subcube $A$, in every restriction to a subcube ([[S45265]]). So a counterexample cannot be certified by $\xi\ge1/F$.
- Polynomial when the intersection lattice of the fixed sets is small with bounded Möbius function ([[S45266]]) or when the fixed sets have few distinct multiplicities ([[S45267]]).
- It would follow from a cover of $Z$ by polynomially many disjoint subcubes in which $Z$ has density $1/\mathrm{poly}(c)$.

Notes: `attacks/auto-S43742-tree-lists/README.md`.

## Evidence

None beyond the cards above. Exhaustive check on $n\le4$ bits and random families on $n\le8$ bits (`attacks/auto-S43742-tree-lists/check_hitting.py`, `attacks/auto-S43742-tree-lists/check_fourier.py`) show product fidelity at least $\frac3{4c}$; they do not compute extents.

## History

- 2026-12-03 created in the owner's session (claim S43742, pull request 162).
