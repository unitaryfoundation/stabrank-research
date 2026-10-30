---
id: S3334
title: Ambient Subflat Codimension-3 Drop and Automatic Elimination of High-Intersection 4-Cells
kind: theorem
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, codimension-drop, ambient-subflat, zero-crosstalk]
uses: [S3000, S3321, S3325, S3329]
related: [S3331, S3335]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3672
statement_sha: b653cad3c3ab289f
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \subset [L]$ be any deep 4-cell of Type $(2+1+1)$, Type $(2+2)$, or Type $(4)$. Let $W_T := \sum_{i=1}^4 W_{l_i}^\perp$ be its joint radical hull and let $I_T := \bigcap_{i=1}^4 H_{l_i} = \bigcap_{i=1}^4 W_{l_i}$ be its intersection flat, of codimension $d_T := \dim W_T = n - \dim I_T$.

1. **Low-Hull Absorption ($d_T \le T_*$):** If $d_T \le T_*$, then $I_T \subset U_{\le T_*}$ by definition of the low-hull union $U_{\le T_*} = \bigcup_{\dim W_S \le T_*} I_S$, so $\Omega_T^\circ = \emptyset$ and $T$ requires **zero** deep pieces.
2. **High-Hull Ambient Codimension-3 Subflat Elimination ($d_T > T_* \ge 3$):** Suppose $d_T > T_*$ (which requires $\dim W_T = 4$ whenever $T_* \ge 3$, i.e., $W_{l_1}, W_{l_2}, W_{l_3}, W_{l_4}$ are 1-codimensional hyperplanes in general position). Then on each locked branch slice $\Omega_{T,b}^\circ$, the three independent relative phase locks define an ambient affine subflat $A_{T,a(b)} \subset \mathbb{F}_2^n$ of codimension **exactly $3$** ($\dim A_{T,a(b)} = n - 3 > n - d_T = \dim I_T$), whereas $A_{T,a(b)} \setminus \Omega_{T,b}^\circ \subset U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$. Thus extending $\Delta_{T,b}(x)$ from the codimension-$4$ flat $I_T$ to the ambient codimension-$3$ subflat $A_{T,a(b)}$ replaces an inclusion-exclusion expansion of $2^4 = 16$ terms on $I_T$ by **a single rank-1 piece** $g_{T,b}(x)$ on $A_{T,a(b)}$ (`S3325`, `S3329`), achieving a 3-codimension drop with zero crosstalk outside $U_{\le T_*}$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): non-ledger objects (hyperplanes $W_l$, $I_T$); $\dim A_{T,a(b)}=n-3$ contradicts $A_{T,a(b)}\subseteq A_T$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: $\dim A_{T,a(b)}=n-3$ contradicts $A_{T,a(b)}\subseteq A_T$, with non-ledger objects; S3672 keeps the codimension drop and the local rank-1 piece.
