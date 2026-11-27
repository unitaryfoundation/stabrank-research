---
id: S3002
slug: leader-hub-full-support-promotion
title: Subflat full-support promotion and proper-sector disengagement of ambient-low 3-cells on high leader-pair hubs
kind: theorem
status: refereed
priority: archived
tags: [Dicke, fixed-k, leader-pair, hub-absorption, full-support, round31]
uses: [S0001, S0047, S0100, S2240, S3000, S3797]
related: [S0023, S0045, S0351, S0622, S2805, S2889]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md]
created: 2026-10-22
date: 2026-10-22
referees: [attacks/round35-repair/referee-R11.md]
statement_sha: 4c79402d93d36980
---

## Statement

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be a high-dimension leader pair with $e_1 = e_2 \ge e_{\mathrm{sh}} + 2$ and $\dim A_{12} > d_2^* \ge T_* + 3$. Partition $[M]$ on the hub flat $F = A_{12}$ at subflat cutoff $T_*^{\mathrm{sub}} := T_* + 2$ into $L_{T_*+2}(A_{12})$, $F_{\mathrm{full}}(A_{12})$, and $F_{\mathrm{prop}}(A_{12})$ as in `S2883`. Then:
1. **(Full-Support Promotion and Degeneracy of $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 3$):** Both $l_1, l_2 \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$. If $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 4$, then $A_{12} \subseteq \mathrm{Ov}_4(H_{\mathrm{deep}})$ and $\mathcal{T}_3(l_1, l_2) = \emptyset$. If $|F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| = 3$, say $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) = \{l_1, l_2, l_3^*\}$, then $\mathcal{T}_3(l_1, l_2) \subseteq \{l_3^*\}$ with $\dim A_{123} = \dim A_{12} \ge T_* + 3$, which is eliminated at zero closure cost by `S3000`.
2. **(Zero-Cost Elimination of Proper High Subflats $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$):** When $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) = \{l_1, l_2\}$, every $l_3 \in \mathcal{T}_3(l_1, l_2) \cap F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$ has $\dim A_{123} \ge T_* + 3$, so its 3-cell $\Omega_{\{l_1,l_2,l_3\}}^\circ$ is unconditionally eliminated at zero closure cost by `S3000`.
3. **(Proper-Sector Disengagement of Surviving Ambient-Low 3-Cells):** Every $l_3 \in \mathcal{T}_3(l_1, l_2)$ contributing to $A_{12} \cap (\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*})$ satisfies $\dim A_{123} \le T_* + 2$ ($l_3 \in L_{T_*+2}(A_{12})$), and at every point $x \in \Omega_{\{l_1,l_2,l_3\}}^\circ$ of such a 3-cell, $T_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}; x) = T_{\mathrm{deep}}(x) \cap F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}) = \emptyset$. Consequently,
   $$A_{12} \cap \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr) \subseteq U_{\le T_*+2}(A_{12}) := \bigcup_{l \in L_{T_*+2}(A_{12})} (A_l \cap A_{12}).$$

## Proof Summary

Since $A_{12} = A_{l_1} \cap A_{l_2}$, $l_1, l_2 \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$. Any $l_3 \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{12}) \cup F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$ has $\dim A_{123} \ge T_* + 3$ and hence $\dim A_{\{l_1,l_2,l_3\},a} \ge T_* + 1$, which `S3000` eliminates at zero cost. Thus any surviving ambient-low 3-cell has $l_3 \in L_{T_*+2}(A_{12})$ and $T_{\mathrm{deep}}(x) = \{l_1, l_2, l_3\}$ disjoint from $F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$. See Theorem 4.1 of `attacks/round31-argon/36-leader-pair-absorption-k3-k5.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Correct. All three clauses are in Thm 4.1 and check; only S3000, S2401 and dimension counts are used. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2802, S2803 entries dropped, edge only per R11.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: S2883 was notation only (R11: S3000, S2401 and dimension counts). Sealed text still names it for the partition.
- 2026-10-30 Only S3000, S2401 and dimension counts are used (R11); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
