---
id: S4274
aliases: [S4274]
kind: definition
title: Reduction of a cell by exact deletions and gap-3 collapses, and phantom-collapsible decompositions
status: stated
priority: normal
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S3721, S3726]
assumes: []
concludes: []
related: [S3525, S3521, S3524, S4275, S4276, S3538]
proofs: []
referees: []
superseded_by:
tags: [definition, phantom-collapsible, m-cells, 01-depth, round36]
lean:
statement_sha: ff1a47842d052039
---

## Statement

Let $t=\sum_{l=1}^Mc_ls_l\in\{0,1\}^{2^n}$ with $s_l=\tau_l\mathbf 1_{A_l}$ stabilizer states (`S0100`), depths $e_l=-v_\varpi(c_l)$, and $H_{>e}=\{l:e_l>e\}$. On a realised cell $\Omega_T$ view $(c_l,\tau_l|_{\Omega_T})_{l\in T}$, with the terms $c_l=0$ omitted, as a family of terms of the equation $\sum_{l\in T}c_ls_l=t$ on $\Omega_T$.

A **reduction** of $T$ is a finite sequence of moves on the current family $(b_j,\tau_j)_{j\in J}$, each of one of two kinds:

- **(E) exact deletion:** delete two terms with $b_{j_1}\tau_{j_1}+b_{j_2}\tau_{j_2}=0$ on $\Omega_T$ (`S3721`);
- **(G) gap-3 collapse:** the collapse of `S3726`: if $e=\max_j(-v_\varpi(b_j))\ge3$ is attained by exactly two indices and every other term has depth at most $e-3$, replace those two terms by the one term $(b_{j_1}\zeta+b_{j_2},\tau_{j_2})$, deleted if its coefficient is $0$.

The final family is written $T^*$; for $|T|\le3$ put $T^*=T$. A reduction is **terminal** if no collapse applies to $T^*$.

For $e_0\in\{1,2\}$, the decomposition $(B,t)$ is **phantom-collapsible above shell $e_0$** if every realised cell $\Omega_T$ with $|T|\ge4$ containing a piece of depth $>e_0$ has a reduction whose final family $T^*$ has at most $3$ terms of depth $>e_0$.

## Description

The definition embedded in [[S3525]], which round 36 refuted (referee N74), split off because two users need the definition only: [[S3538]] and the corrected digraph theorem [[S4276]]. The notion is the root's. The root cited [[S3521]] and [[S3524]] for the moves; both are refuted, in clauses the definition does not need. Their true parts are [[S3721]] (exact deletion) and [[S3726]] (gap-3 collapse on $\Omega_T$, never on $W_T$). Theorem statements about the root's clauses are in [[S4275]].

Both moves preserve the equation on $\Omega_T$. Neither raises the number of terms of depth $>e_0$, so a reduction as in the definition can be continued to a terminal one by collapses, which stop by [[S3726]]. In a terminal $T^*$ with at most $3$ terms above shell $2$ and top shell $e^*\ge3$, parity leaves exactly two top terms, and the next shell is $e^*-1$ or $e^*-2$: this is the last alternative of [[S3726]].

"Exists a reduction" is the reading used by referee N74. A reduction need not be unique, and the sets of deleted and collapsed pairs depend on it.

## Evidence

- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Definition 1.6.
- `attacks/round36-referee/referee-N74.md`, S3525, "Clauses that stand".

## History

- 2026-10-31 created in round 36 by agent Y11, split from S3525.
- 2026-10-31 Created by Y11: the definition split from S3525. attacks/round36-referee/Y11-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N118.md`): Correct. A definition, so nothing to prove. Both moves are well defined: $\zeta$ exists by S3726, zero terms are omitted. The Description's monotonicity and terminal claims check. |
- 2026-10-31 A definition card, so it stays `stated`; the referee found it well defined.
