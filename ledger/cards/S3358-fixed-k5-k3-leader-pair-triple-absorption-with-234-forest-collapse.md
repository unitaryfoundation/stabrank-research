---
id: S3358
title: Fixed k=5 and k=3 Leader-Pair Triple Absorption with 2-3-4 Forest Collapse
kind: theorem
status: refuted
referees: []
priority: normal
tags: [gaussian-integers, symplectic-geometry, k5-frontier, k3-frontier, spanning-forest, 4-overlap]
uses: [S2680, S2683, S2860, S2941, S3060, S3061, S3062, S3346, S3348, S3351, S3356, S3840]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: d3c5e54c9f01f854
---

## Statement

1. **Fixed $k = 3$ (Ambient Dimension $6$, Target Budget $16$):** At $k = 3$, every $2$-way intersection $A_{12}$ has $\dim_{\mathbb{F}_2}(A_{12}) \ge 2$ and $\dim_{\mathbb{F}_2}(L_{12}) \le 5$, so $r_{12} \in \{0, 1, 2\}$. Every generic $4$-way intersection $A_{1234}$ has codimension $d_{34} \in \{2, 3, 4\} \ge r_{12}$ in $A_{12}$ and is **automatically isotropic** ($r^{(4)} = 0$). By Theorem `S3353` (Regimes II and III) and Theorem `S3356`, every pure $4$-cell $\Omega_{T_4}^\circ$ at $k=3$ is either phantom ($\Omega_{T_4}^\circ = \emptyset$) or locked and absorbed at **zero $4$-way flat cost** by the $2$–$3$–$4$ spanning-forest exchange, with all pure $5$-cells on locked $4$-cell atoms $100\%$ extinct (`S3346`).

2. **Fixed $k = 5$ (Ambient Dimension $10$, Target Budget $64$):** At $k = 5$, $r_{12} \in \{0, 1, 2, 3\}$. For every $4$-tuple $T_4$ with $\mathrm{codim}_{A_{12}}(A_{1234}) \ge 3 \ge r_{12}$, $A_{1234}$ is automatically in the isotropic threshold range; and for every $3$-tuple $T_3 = \{l_1, l_2, l_3\}$ locked on $Q_{T_3}^{\mathrm{act}}$, Theorem `S3346` ($m=3$) guarantees that **no pure $4$-cell $\Omega_{T_3 \cup \{l_4\}}^\circ$ can intersect $Q_{T_3}^{\mathrm{act}}$**, while Theorem `S3351` absorbs both $T_3$ and any locked sibling $4$-cell on the complementary slice via the pairwise relative-phase flats $B_{l_1 l_j}(\zeta_j)$ with **zero $3$-way or $4$-way flat cost**.

## Proof Summary

At $k=3$, $2k = 6$, so $\dim(V_{12}) \le 4$ and $\dim(\ker \ell_{12}) \le 3$, forcing $2r_{12} \le 2$ (or $4$ when $A_1 = A_2$), hence $r_{12} \le 2 \le d_{34}$ for every generic $4$-way intersection $A_{1234}$, placing $A_{1234}$ in Regime II or III of `S3353`. At $k=5$, $2k = 10$, so $r_{12} \le 3$, and applying `S3346` ($m=3, 4$) together with `S3351` and `S3356` eliminates all $3$-way and $4$-way flat costs on locked atoms.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): same toy model

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05b-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: toy ranges, $r_{12}\le2$ false by S3689 with $r=3$; true content is S3346; no successor.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
