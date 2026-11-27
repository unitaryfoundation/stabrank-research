---
id: S3165
aliases: [S3165]
kind: theorem
title: Layer-cell hull codimension-2 puncture law and telescoping coset elimination of phantom subflats
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0543, S2360, S2620, S2621, S3163, S3805, S3970, S4090, S4114, S4156, S4160]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2108, S2149, S2801]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md]
referees: [attacks/round35-repair/referee-R18.md]
superseded_by:
tags: [Dicke, layer-cell-hull, codimension-2-puncture, telescoping-coset, phantom-subflat, round31]
statement_sha: 1b47634c80ad1575
---

## Statement

Let $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ be any layer-active cell ($\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$), and define its layer-cell affine hull
$$F_*(T) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T, \qquad d_*(T) := \dim F_*(T), \qquad \rho_*(T) := \rho_{\mathrm{eff}}\big(T, F_*(T)\big) \le \rho_{\mathrm{eff}}(T) \le |T_{\mathrm{red}}|.$$
Then:
1. **(Direct RREF Bound on $F_*(T)$ and Universal Codimension-$\ge 2$ External Puncture Law):**
   By [[S2420]](1) applied to $F_*(T)$, $|\Omega_T^\circ| \le |F_*(T) \cap \Lambda_k| \le D_k(d_*(T))$, sharpening every term $D_k(\dim A_T)$ in [[S2623]](1) to $D_k(d_*(T))$. Moreover, on $F_*(T)$:
   - $P_T^{\in \mu_4}|_{F_*(T)} \not\equiv 0$ and $P_T^{\ne 0}|_{F_*(T)} \not\equiv 0$, with $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_{F_*(T)}), \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_{F_*(T)}) \le 3(\rho_*(T) - 1)$ and $|\operatorname{supp}_{F_*(T)}(P_T^{\ne 0})| \ge 2^{d_*(T) - \psi_{\mathrm{rel}}(\rho_*(T))}$;
   - By [[S2842]](2) and [[S2801]](1), **every** external piece $l' \in (H \setminus T) \cup L$ with $F_*(T) \cap A_{l'} \ne \emptyset$ satisfies
     $$\mathrm{codim}_{F_*(T)}\!\big(F_*(T) \cap A_{l'}\big) \ge 2 \qquad \Big(\dim(F_*(T) \cap A_{l'}) \le \min\big(\dim A_{l'},\; d_*(T) - 2\big)\Big).$$
2. **(Telescoping Coset and Point-Anchored Hyperplane Elimination of Any Phantom Subflat on $F \subseteq A_T$):**
   For any affine flat $F \subseteq A_T$ (e.g. $F = F_*(T)$ or $F = A_T$) and any proper subflat $A_{T'} \cap F \subsetneq F$ ($T' \supsetneq T$) of relative codimension $c := \mathrm{codim}_F(A_{T'} \cap F) \ge 1$ ($c \ge 2$ when $F = F_*(T)$):
   - By [[S2881]], the telescoping coset partition $F \setminus A_{T'} = \bigsqcup_{j=1}^c F_j$ ($\dim F_j = \dim F - j$) covers $100\%$ of $\Omega_T^\circ \cap F$ by $c$ affine flats $F_j$ that are **completely disjoint from $A_{T'}$** ($A_{T'} \cap F_j = \emptyset$);
   - For any anchor point $x_0 \in \Omega_T^\circ \cap F$, there is an affine hyperplane coset $H_{T'}(x_0) \subsetneq F$ ($\dim H_{T'}(x_0) = \dim F - 1$) containing $x_0$ and disjoint from $A_{T'}$ ([[S2483]]), on which $P_T^{\in \mu_4}(x_0) = P_T^{\ne 0}(x_0) = 1$ and $\rho_{\mathrm{eff}}(T, H_{T'}(x_0)) \le \rho_{\mathrm{eff}}(T, F)$.

## Description

Combines the layer-cell affine hull $F_*(T) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ (`S2801`, `S2842`) and bidirectional telescoping coset splitting (`S2881`) with `S3163`–`S3164`. Working on $F_*(T)$ rather than $A_T$ guarantees $g_T^H|_{F_*(T)} \not\equiv 0$, lowers the effective phase rank to $\rho_*(T) \le \rho_{\mathrm{eff}}(T)$, forces every external puncture $F_*(T) \cap A_{l'}$ ($l' \in (H \setminus T) \cup L$) to have codimension at least $2$ in $F_*(T)$, and allows any remaining phantom subflat $A_{T'}$ to be eliminated cleanly via telescoping outer cosets $F_j \subseteq F \setminus A_{T'}$.

## Evidence

Proved in `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md` (Section 5, Theorem 5.2).

## History

- 2026-10-22 created in round 31 Wave 3 by Agent 44.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Correct. Every clause checked; hull codim $\ge2$, telescoping partition, anchor hyperplane are elementary and follow from S2420, S2842, S2881, S2483, S3163. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: one hyperplane through $x_0$ missing $A_{T'}$.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: uses only the indicator definition; degrees come from S3163.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; route 44 proof takes the codimension from S2842(2) with $E=\Omega_T^\circ$ alone.
- 2026-10-30 attacks/round36-referee/Z2-report.md: clause 1 uses S2420(1), which stands; the sealed citation means S4090(1).
- 2026-10-30 attacks/round36-referee/Z4-report.md: clause 1 sharpens the cell terms of S2623(1), which stand in cell form as S4114(1).
- 2026-10-30 Uses S2842(2) with $E=\Omega_T^\circ$, which S4156(2) covers as written; attacks/round36-referee/Z8-report.md.
- 2026-10-30 Clause 2 uses the partition and disjointness only, S4160(1) and (2), attacks/round36-referee/Z9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
