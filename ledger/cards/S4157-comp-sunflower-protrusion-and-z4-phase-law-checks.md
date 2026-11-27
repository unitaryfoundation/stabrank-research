---
id: S4157
aliases: [S4157]
kind: computation
title: Script checks of sunflower protrusion, reconstruction multiplicities, hyperplane immunity and Z4 phase laws at k = 3 and k = 5
status: proved
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: []
assumes: []
concludes: []
related: [S2845, S2840, S2841, S4150, S4151, S4156]
proofs: [scripts/r31_28_sunflower_protrusion_check.py, attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#sec-6, attacks/round36-referee/referee-N12.md]
referees: []
superseded_by:
tags: [round36, Dicke, computation, sunflower, codimension-1-immunity, z4-phase-law]
lean:
statement_sha: 59c829ceaadc57dd
---

## Statement

The script `scripts/r31_28_sunflower_protrusion_check.py` asserts the following.
1. Across all $\binom{35}{3} = 6545$ triples of weight-3 vectors in $\Lambda_3(\mathbb{F}_2^7)$: $|x_1 + x_2 + x_3| = 9 - 2|\operatorname{Maj}(x_1, x_2, x_3)| = 9 - 2|X_1 \cap X_2| - 2|X_3 \cap (X_1 \triangle X_2)| \in \{1, 3, 5, 7, 9\}$, with $|x_1 + x_2 + x_3| = 3 \iff \alpha_2 + \alpha_3 = 3$.
2. For all $k \in \{3, 5\}$, all core sizes $r \in \{0, \dots, k-1\}$ and all $p \in \{3, 4, 5, 6\}$, on one explicit $p$-sunflower: $|F_p| = 2^{p-1}$, $|w_c| = k + 2j(k - r)$ for $|c| = 2j + 1$, and $F_p \cap \Lambda_k = \{x_1, \dots, x_p\}$.
3. For $k = 3$ and $r \in \{1, 2\}$, the number of pairs (core, unordered partition of the rest of a fixed support into three petals) equals the formula value $M_{\mathrm{sf}}(3, r)$, namely $105$ and $10$. The other values $M_{\mathrm{sf}}(3, 0) = 280$ and $M_{\mathrm{sf}}(5, r) = (126126, 75075, 15400, 1260, 35)$ are formula evaluations, printed and not asserted.
4. For $p \in \{3, 4, 5\}$, each of the $2(2^{p-1} - 1) \in \{6, 14, 30\}$ affine hyperplanes of $F_p \cong \mathbb{F}_2^{p-1}$ meets $\{x_1, \dots, x_p\}$.
5. For each of $50$ random $\mathbb{Z}_4$-quadratic forms on $\mathbb{F}_2^{10}$, at one random choice of points, $q(x_1 + x_2 + x_3) \equiv q(x_2) + q(x_3) - q(x_1) + 2\widetilde{B}(x_2 + x_1, x_3 + x_1) \pmod 4$ and $\sum_{\epsilon \in \{0, 1\}^3} (-1)^{|\epsilon|} q(x_0 + \epsilon \cdot u) \equiv 0 \pmod 4$. At $(k, n) \in \{(3, 9), (5, 11)\}$, a disjoint pair $(x_1, x_2)$ sends exactly $\binom{2k}{k} \in \{20, 252\}$ vectors of $\Lambda_k$ into $\Lambda_k$ and all others into $\Lambda_{k+2} \cup \dots \cup \Lambda_{3k}$.

## Description

Corrected form of S2845, whose clause 3 claims that all eight multiplicities "match exhaustive combinatorial enumeration". In the script `if k == 3 and r >= 1` gates the only count, and that loop counts (core, partition) pairs, that is the formula, not sunflowers. The values are nevertheless right: the referee and agent Z8 recomputed all eight by hand from the formula in S2841(2).

Clause 5 now says what the script tests, one random point set per form. Injectivity of the translation is not tested and is trivial.

`uses` is empty: S2840 to S2844 are the subjects of these checks, not premises, so they are `related`. A failure of a later card cannot taint a record of what a script asserts.

## Evidence

Script read in round 36 by referee N12 and agent Z8, and not re-run in that round. Route 28 section 6 reports that all checks pass.

## History

- 2026-10-30 created in round 36 by agent Z8 as the corrected form of S2845.
- 2026-10-30 Created as corrected S2845: states what the script asserts; attacks/round36-referee/Z8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
