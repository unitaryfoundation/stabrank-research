---
id: S3357
title: Fixed k=7 Pruned Ov4 Decomposition and Super-Quadratic Reduction
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, k7-frontier, 4-overlap, 5-overlap, spanning-forest]
uses: [S2680, S2683, S2860, S2863, S2864, S2865, S2941, S2948, S2951, S2952, S3000, S3063, S3066, S3085, S3101, S3104, S3346, S3348, S3351, S3353, S3356, S3840, S3848, S3750, S3923, S3928, S3664, S3667]
related: [S0023, S0045, S0351, S0622, S1908, S2107, S2108, S2149, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: ef05d30a9a9a67c6
---

## Statement

Fix $k = 7$ (ambient dimension $2k = 14$, target budget $2^{k+1} = 256$). Under the $k=7$ valuation-shell stratification (`S2863`–`S2865`, `S2948`–`S2953`, `S3063`, `S3081`–`S3089`, `S3101`–`S3104`) with shallow threshold $e_{\mathrm{sh}}$ and $M = |H_{\mathrm{deep}}| \le 6$:

1. **Symplectic Rank Bound at $k=7$:** On every $2$-way intersection $A_{12}$ ($\dim_{\mathbb{F}_2} A_{12} \ge 10$), the parity hyperplane $L_{12} = \{\ell_{12} = 0\}$ has dimension $\ge 9$, and the quadratic character $\beta_{12}$ has symplectic half-rank $r_{12} \in \{0, 1, 2, 3, 4, 5\}$.

2. **Elimination of the $\binom{M}{4}$ $4$-Cell Penalty off $\mathrm{Ov}_5(H_{\mathrm{deep}})$:** By Theorem `S3356`, across all $\binom{M}{4} \le 15$ deep $4$-tuples $T_4 \in \binom{H_{\mathrm{deep}}}{4}$:
   - Every $4$-tuple with $r^{(4)} \ge 1$ (in particular, every $4$-tuple with $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$) forces at least $\frac{1}{4}|A_{1234}|$ into $U_{\le 3} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.
   - Every isotropic $4$-tuple ($r^{(4)} = 0$) is either phantom ($\Omega_{T_4}^\circ = \emptyset$, cost $0$) or locked ($\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$), in which case its $4$-cell discrepancy vanishes identically modulo $\varpi^{-e_{\mathrm{sh}}} R$ under the pairwise $2$–$3$–$4$ spanning-forest exchange of Theorem `S3351` at **zero $4$-way flat cost**, while simultaneously extinguishing all pure $5$-cells $\Omega_{T_4 \cup \{l_5\}}^\circ$ on the locked slice (`S3346`).

3. **Concrete $k=7$ Residual Frontier Reduction:** Consequently, at $k=7$, the $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ obstruction in `S3103` requires **zero additional $4$-way intersection flats** beyond the pairwise $2$-cell Lagrangian foliation and $3$-cell tree-surgery budget; the entire $k=7$ outside-layer conditional frontier is reduced from $\mathrm{Ov}_4(H_{\mathrm{deep}})$ to the **$5$-overlap / $6$-overlap deep core** $\mathrm{Ov}_5^{\mathrm{un-locked}}(H_{\mathrm{deep}}) \cup \mathrm{Ov}_6(H_{\mathrm{deep}})$ (which for $M = 5$ consists of at most a single $5$-tuple $T_5 = H_{\mathrm{deep}}$, and for $M \le 4$ is **strictly empty**: $\mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$!).

4. **Unconditional Closure of $M = 4$ Deep Configurations off Non-Isotropic $2$-Cells:** In particular, for every configuration with $M = |H_{\mathrm{deep}}| = 4$, $\mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$ holds identically, so Theorem `S3356` resolves the unique $4$-cell $T_4 = H_{\mathrm{deep}}$ on $\Omega$ with **zero $4$-way flat cost** whenever the pairwise $2$-cell slices $B_{l_1 l_j}(\zeta_j)$ are isotropic!

## Proof Summary

At $k=7$, $\dim_{\mathbb{F}_2}(A_{12}) \ge 14 - 4 = 10$ and $\dim_{\mathbb{F}_2}(L_{12}) \ge 9$, so $2r_{12} \le 10$, giving $r_{12} \le 5$. Applying `S3353` and `S3356` to $\Omega \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ eliminates all $3$-way and $4$-way flat costs on $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ and extinguishes all pure $5$-cells on locked $4$-cell atoms via `S3346`. When $M \le 4$, $\binom{H_{\mathrm{deep}}}{5} = \emptyset \implies \mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$, so the reduction is complete on all of $\Omega$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): toy model: "ambient dimension $2k=14$", "$M\le6$"

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05b-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: toy $2k=14$, $M\le6$, and $r_{12}\le5$ false by S3689 with $r=6$; true clauses are S3683, S3694, S3346; no successor.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840, S2953 to S3848 for absorption.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3081 to S3750, S3923, S3089 to S3928, S3664, S3667.
