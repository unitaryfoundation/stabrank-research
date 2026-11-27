---
id: S3809
aliases: [S3809]
kind: theorem
title: single-atom forcing on a 3-cell under a depth gap, corrected real-phase range
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2120, S2500, S2501, S3808]
assumes: []
concludes: []
related: [S2502, S2503, S2509]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round36-referee/referee-N29.md]
superseded_by:
tags: [three-way-cell, depth-step-dichotomy, phase-atom, round35]
lean:
statement_sha: 7660e6b38995fedf
---

## Statement

In the setting of [[S3808]], suppose one of the following holds:

(a) $e_i\ge\max(e_k,0)+3$;
(b) $e_k\ge1$ and $e_i\ge e_k+2$;
(c) $e_i>e_k\ge2$ and $\tau_k/\tau_j$ is real-valued on $\Omega_T$ (in particular if all phases are real).

Then $\tau_i/\tau_j\equiv\zeta_{ij}\in\mu_4$ is constant on $\Omega_T$, and $-v_\varpi(c_i\zeta_{ij}+c_j)=e_k$ if $e_k\ge1$, while $c_i\zeta_{ij}+c_j\in R$ if $e_k\le0$.

## Description

Clause 2 of [[S2502]] with the third disjunct corrected from $e_i>e_k\ge1$ to $e_i>e_k\ge2$. The root's disjunct is false at $e_k=1$: $n=2$, $s_i=(-1)^{x_1}$, $s_j=1$, $s_k=(-1)^{x_2}$, $c=(\frac12,\frac i2,\frac{1-i}2)$ has depths $(2,2,1)$, integral $t=(1,0,i,i-1)$ on $00,10,01,11$, and $\Theta_{ij}=\{1,-1\}$. Route 11 states the disjunct only in prose after (1b), and the derivation there needs $e_k\ge2$.

Proof. If $|\Theta_{ij}(T)|\ge2$, then (a) contradicts [[S3808]](1), (b) contradicts [[S3808]](2), and (c) contradicts [[S3808]](3), since two real values cannot have ratio $\pm i$. The final sentence is [[S2501]](3).

Remark. For a linearly independent real tuple and a $0/1$ target the coefficients are rational, depths are even, and (b) already covers every $e_i>e_k\ge1$, so the root's disjunct holds in that case.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Theorem 2.2(1b), (2) and proof.
- Counterexample at $e_k=1$: `attacks/round35-repair/referee-R04.md`, S2502.

## History

- 2026-10-30 created in round 35 by agent W2-B as the primary successor of S2502.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N29.md`): Correct. (a), (b), (c) contradict S3808(1), (2), (3), and $\Theta_{ij}(T)\ne\emptyset$ gives one atom. The last sentence is S2501(3), re-derived. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
