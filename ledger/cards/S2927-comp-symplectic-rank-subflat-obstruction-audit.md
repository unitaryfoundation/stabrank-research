---
id: S2927
aliases: [S2927]
kind: computation
title: Computational verification of symplectic rank obstruction and minimum atom density on 3-cell subflats
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2926]
assumes: []
concludes: []
related: [S2149, S2346]
proofs: [attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-4, scripts/round31_wave2_dicke_ov3.py]
referees: [attacks/round35-repair/referee-R10.md]
superseded_by:
tags: [computation, symplectic-rank, quadric-atom, 3-cell, round31-wave2]
statement_sha: b79ad057e707170d
---

## Statement

Across $5{,}400$ affine subflats $A_{123} \subseteq A_{12} \cong \mathbb{F}_2^d$ ($d \in \{4, 5, 6, 7\}$) of codimension $c < r_{12}$ for quadratic phase pairs $(\tau_1, \tau_2)$ of symplectic rank $2 r_{12} \in \{2, 4, 6\}$ ($r_{12} \in \{1, 2, 3\}$), $0$ subflats ($0.00\%$) avoid $Q_{12}(+1)$ or $Q_{12}(-1)$, and $100\%$ of subflats satisfy $\min(|A_{123} \cap Q_{12}(+1)|, |A_{123} \cap Q_{12}(-1)|) / |A_{123}| \ge \frac{1}{2} - 2^{-(r_{12} - c + 1)}$, achieving the exact theoretical minima $0.250000$, $0.375000$, and $0.437500$ for $r_{12} - c = 1, 2, 3$ respectively, while isotropic subflats avoiding one sign first appear at the critical codimension $c = r_{12}$.

## Description

Benchmarks the minimum quadric-atom intersection density $\min(|A_{123} \cap Q_{12}(\pm 1)|)/|A_{123}|$ across random $\mathrm{GL}_d(\mathbb{F}_2)$-transformed quadratic forms of symplectic rank $2 r_{12} \in \{2, 4, 6\}$ on $\mathbb{F}_2^d$ ($d = 4, 5, 6, 7$) and subflats of codimension $c \in \{0, 1, \dots, r_{12}\}$, confirming [[S2926]] and its sharpness at $c = r_{12}$.

## Evidence

Verified in `scripts/round31_wave2_dicke_ov3.py` (Experiment 4) and documented in `attacks/round31-argon/32-computational-wave2-dicke-ov3.md` (Section 4.2).

## History

- 2026-10-22 created and verified in round 31 wave 2 by Agent 32.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R10.md`): Correct. Script tests the card: $5{,}400$ trials confirmed by count, zero avoidance and density bound asserted, minima printed in the table. Read, not run. |
- 2026-10-31 Computation on one quadratic form; route 32 and its script never cite S2340 or S2341; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
