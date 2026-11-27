---
id: S37101
aliases: [S37101]
kind: proposition
title: LNP0 is false - the 12-cycle of K66 cut into four rectangles around the chord rectangle is a five-term profile-minimal optimal decomposition with a top term in the zero set of its sum
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S0030, S37100]
assumes: []
concludes: []
related: [S36863, S36864, S36990, S36862, S36476, S36822, S36865, S36991, S0316]
proofs: [attacks/round55-beyond-linear/19-LNP0-adversary.md]
referees: [attacks/round55-beyond-linear/21-referee-19.md]
superseded_by:
tags: [padding, local, counterexample, W-state, product, second-layer]
lean:
statement_sha: 659612adb9dd9f23
---

## Statement

On $12$ qubits with blocks $B_1=\{1,\dots,6\}$, $B_2=\{1',\dots,6'\}$ put $x_{ij}=e_i+e_j$ ($i\in B_1$, $j\in B_2$), $\omega_I=\sum_{i\in I}|e_i\rangle$, and $R_{I,J}=\omega_I\otimes\omega_J$ for 2-sets $I\subseteq B_1$, $J\subseteq B_2$. Let $C$ be the set of the twelve $x_{ij}$ with $\{i,j\}$ an edge of the cycle $1\,1'\,2\,2'\,3\,3'\,4\,4'\,5\,5'\,6\,6'\,1$, and $h=\mathbf 1_C=\sum_{x\in C}|x\rangle$. Then
$$h=R_{\{1,2\},\{1',2'\}}+R_{\{3,4\},\{2',3'\}}+R_{\{4,5\},\{4',5'\}}+R_{\{1,6\},\{5',6'\}}-R_{\{1,4\},\{2',5'\}},$$
$\chi(h)=5$, these five terms form an optimal decomposition of $h$ whose dimension profile ($n_2=5$) is lexicographically minimal among optimal decompositions of $h$, every term has support dimension $2$, and $h$ vanishes on the support of $t=R_{\{1,4\},\{2',5'\}}$. Hence the statement of S36863 fails for $r_0=4$.

## Description

The first counterexample to LNP0, at the first size left open by S36990 (no local padding with at most four terms), so S36990 is sharp. Mechanism: each of the four rectangles contains three consecutive edges of the cycle and one chord (its apex); the four chords $12',42',45',15'$ form the rectangle $t$, which cancels them. In the language of the referee of line 12 it is the $(0,0,4)$ type with parallel faces (the faces are the four points of $A_t$), real phases, generic linear data. Proof: $C$ is a 12-point affine circuit (affine relations among grid points are even subgraphs), so S37100(a) gives $\chi(h)\ge5$ and S37100(b) excludes any five-term decomposition with all dimensions $\le2$ and one of dimension $\le1$, which is what a lexicographically smaller profile would need. Abstract form: four 2-flat petals through the four points of a 2-flat, with the twelve other petal points a 12-circuit (10 qubits). The terms are products of two-point W-type states, all supports lie in $\mathrm{Odd}_{B_1}\times\mathrm{Odd}_{B_2}$, and $h$ is the restriction of $W_6\otimes W_6$ to $C$; its block projections are 1. Consequences in S37102 (every block projection, no local proof of NP or NP-B). It does not refute S36476 or S36822, which concern $W_a\otimes W_b$ only (see S37103). The same vector also has an unpadded decomposition of the same profile (S37104).

## Evidence

`attacks/round55-beyond-linear/19-LNP0-adversary.md`, Sections 1.1 (Theorem 1) and 1.2.

## History

- 2026-11-23 created in round 55 by line 19 (LNP0 adversary).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/21-referee-19.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
