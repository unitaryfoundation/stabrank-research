---
id: S2606
aliases: [S2606]
kind: computation
title: Computational audit of column-class graph decompositions and outside-layer protrusion on n = 5, 6, 7
status: proved
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2140, S2604, S2605]
assumes: []
concludes: []
related: [S0338, S0351, S1125, S2149, S2240]
proofs: [attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-4, scripts/round31_argon_audit.py]
referees: []
superseded_by:
tags: [computation, Dicke, layer-2, layer-3, column-multiplicity, protrusion]
statement_sha: 2285d2657dadc46e
---

## Statement

Across $14{,}400$ affine flats $A = \{x \in \mathbb{F}_2^n : Mx = b\}$ tested over $n \in \{5, 6, 7\}$ and all dimensions $1 \le d \le n-1$, the clique ($b=0$) and complete-bipartite ($b \ne 0$) graph decomposition of $A \cap \Lambda_2$ (`S2604`), the exact column-class formula for $|A \cap \Lambda_3|$ (`S2605`), and the universal column-multiplicity bound $|A \cap \Lambda_k| \le \frac{m_{\max}(A)}{k}\binom{n}{k-1}$ for $k \in \{2, 3, 4\}$ hold with $0$ exceptions. The minimum outside-layer protrusions $\min_{\dim A = d} |A \setminus \Lambda_2|$ for $d = 1, 2, 3, 4, 5, 6$ are $0, 0, 2, 6, 17, 43$ (matching $2^d - \binom{d+1}{2}$ for $d \ge 3$), and $\min_{\dim A = d} |A \setminus \Lambda_3|$ for $d = 1, 2, 3, 4, 5, 6$ are $0, 0, 2, 4, 12, 29$.

## Description

Provides exhaustive and randomized finite-$n$ verification of the column-class structure of $A \cap \Lambda_k$ for $k = 2, 3, 4$ and tabulates the exact maximum layer intersections $\max |A \cap \Lambda_k|$ stratified by $(d, \mathbf{1}_{b=0}, m_{\max}(A))$ on $n = 5, 6, 7$.

## Evidence

Verified in `scripts/round31_argon_audit.py` (Task 4) and tabulated in `attacks/round31-argon/16-computational-audit-dicke-sl.md` (Section 4).

## History

- 2026-10-22 created and verified in round 31 by Agent 16 (Route 16).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
