---
id: S36863
aliases: [S36863]
kind: conjecture
title: Conj LNP0 - no profile-minimal optimal decomposition of any vector has a term of maximal dimension whose support lies in the zero set of the vector
status: refuted
priority: normal
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S36860, S36862, S36864, S36476, S36822, S36474, S36865]
proofs: []
referees: []
superseded_by:
tags: [padding, structure, local, second-layer]
lean:
statement_sha: 3c3b6d0d8cf84916
---

## Statement

For every integer $r_0\ge1$ the following holds. Let $h$ be a nonzero vector on $n$ qubits, $S$ a set of $\chi(h)\le r_0+1$ pairwise non-proportional stabilizer states with nonzero coefficients summing to $h$, chosen so that the vector $(n_D)_D$, $n_D=\#\{u\in S:\dim A_u=D\}$, read from the largest $D$ down, is lexicographically minimal among all such sets. Then no $t\in S$ with $\dim A_t=\max_{u\in S}\dim A_u$ has $h(x)=0$ for all $x\in A_t$.

## Description

The exact class of paddings that survive every unpadding move reading only the padded sub-sum (S36860(b)), stated as its emptiness. Necessary conditions on a counterexample: $|S|\ge4$, $\sum e\ge|S|+1$ (S36474), at least two partners sticking out of $A_t$ in $\ge2$ directions, $A_t$ of codimension $\ge2$ in the affine hull of $\mathrm{supp}\,h$ (S36860). By S36862 a counterexample, if any exists, exists at every block projection and with a shared block-directed Pauli. Every explicit candidate on record fails because its sum has smaller rank (halved carving and carving chains, S36550 and its referee; bent paddings; the real 4-term template, S36865); the complex and degenerate 4-term templates are untested. Not a restatement: no target, no size hypothesis; no lower bound on any stabilizer rank implies it. It implies NP and NP-B at every threshold (S36864).

## Evidence

`attacks/round55-beyond-linear/12-padding-adversary.md`, Sections 1.3 and 2.

## History

- 2026-11-22 created in round 55 by line 12.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refuted: see S37101.
