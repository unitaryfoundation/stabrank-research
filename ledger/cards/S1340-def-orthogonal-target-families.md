---
id: S1340
aliases: [S1340]
kind: definition
title: orthogonal target families - weight-mod-q classes t_(q,j), majority, sparse cubic phase states and zero sets
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004]
related: [S0302, S0303, S0307, S1341, S1342, S1343]
proofs: []
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [targets, T-count, transfer, round29]
lean:
statement_sha: 31466994a2a1936d
---

## Statement

For $n\ge1$, $x\in\mathbb F_2^n$ and $|x|$ the Hamming weight: $t_{q,j}=\mathbf 1_{\{|x|\equiv j\ (\mathrm{mod}\ q)\}}$ for integers $q\ge2$, $0\le j<q$; $\mathrm{maj}_n=\mathbf 1_{\{2|x|\ge n\}}$; for a cubic $\mathbb F_2$-polynomial $c$ with $s$ monomials of degree $3$, the phase state $\phi_c=\sum_x(-1)^{c(x)}|x\rangle$ and the zero-set indicator $z_c=\mathbf 1_{\{c=0\}}$; the ring cubic $c_{\rm ring}=\sum_{i\in\mathbb Z_n}x_ix_{i+1}x_{i+2}$ ($n\ge3$).

## Description

The candidate targets of round 29 route 37, chosen because each is prepared from $|+\rangle^{\otimes n}$ by a postselected Clifford circuit with $O(n)$ magic states (T-count accounting in [[S1342]], [[S1343]]), so a lower bound $\Omega(n^\alpha)$ on any of them transfers to $\chi(T^{\otimes m})=\Omega(m^\alpha)$ as in [[S0303]]. $t_{4,1}$ is the sieve target of [[S0182]]; $t_{2^a,j}$ for $a\ge3$ are $T^{\otimes n}$ in disguise ([[S1341]]); $t_{3,j}$ and $\mathrm{maj}_n$ are the targets of high approximate $\mathbb F_2$-degree on which level counting does not collapse ([[S1346]]).

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` sections 1 and 3.

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 checked by round 29 route 40 (`attacks/round29-depth/40-referee-37.md`): well formed. Definition, status stays `stated`.
