---
id: S2863
aliases: [S2863]
kind: theorem
title: Exponential subflat-cover lower bound for non-flat quadric complements on deep intersections
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2242, S2342, S2403, S2860, S2861, S2862, S4090]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S4154]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4154
tags: [quadric-complement, subflat-cover, symplectic-rank, isotropic-subflat, 4-overlap-forcing, round31]
statement_sha: a88739ce57e14254
---

## Statement

In the setting of [[S2861]] and [[S2862]], let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$, or $E \ge 3$ at $e_{\mathrm{sh}} = 0$) be $\varpi^3$-normalized deep pieces with relative symplectic rank $2r_{12} \ge 2$ ($r_{12} \ge 1$) on $A_{12} = A_{l_1} \cap A_{l_2}$ of dimension $d_{12} := \dim A_{12} \ge T_* + \lceil\log_2(16|L|)\rceil$ with $2^{d_{12}} \ge 16\, D_k(d_{12})$. Then:
1. **(Exponential Lower Bound $\ge 2^{r_{12}-3}$ for Isotropic 3-Cell Covers of $A_{12} \setminus Q_{12}(-1)$):**
   Every 3-way intersection flat $B = A_{12} \cap A_{l_3}$ ($l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$) that avoids forcing $\ge \frac{1}{4}|B|$ into $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$ must be totally isotropic for $B_{\beta_{12}}$, satisfying $\mathrm{codim}_{A_{12}}(B) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0)$ and $|B| \le 2^{d_{12} - r_{12} - \mathrm{codim}_{W_{12}}(W_{12}^0)}$. Consequently, any collection $\mathcal{F}_{\mathrm{iso}}$ of such isotropic 3-way subflats covering at least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ must have cardinality at least
   $$|\mathcal{F}_{\mathrm{iso}}| \ge 2^{r_{12} - 3} \qquad \bigl(\text{and } |\mathcal{F}_{\mathrm{iso}}| \ge 2^{r_{12} - 1} \text{ when } \ell_{12} \text{ is non-constant on } A_{12}\bigr).$$
2. **(Unconditional 4-Way Overlap Forcing When $r_{12} \ge \lceil\log_2(|H_{=E-1}| + |H_{=E-2}|)\rceil + 4$):**
   Partition $H_{=E-1} \cup H_{=E-2} = \mathcal{I}_{12}^{\ge r_{12}} \sqcup \mathcal{I}_{12}^{< r_{12}}$ according to whether $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}$ or $< r_{12}$. Then
   $$\Bigl|\bigcup_{l_3 \in \mathcal{I}_{12}^{\ge r_{12}}} \bigl(C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}\bigr)\Bigr| \le \bigl(|H_{=E-1}| + |H_{=E-2}|\bigr) 2^{d_{12} - r_{12}}.$$
   Whenever $r_{12} \ge \lceil\log_2(|H_{=E-1}| + |H_{=E-2}|)\rceil + 4$, at least half of $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ must be covered by $\mathcal{I}_{12}^{< r_{12}} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$, forcing
   $$\bigl|\bigl(A_{12} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr) \setminus (\Lambda_k \cup U_{\le T_*})\bigr| \ge \frac{1}{16\bigl(|H_{=E-1}| + |H_{=E-2}|\bigr)} 2^{d_{12}}$$
   and producing a 4-tuple $J = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ with $\mathrm{codim}_{A_{12}}(A_J) \le 2\lceil\log_2 M\rceil + 6$.

## Description

Proves the quadric-complement subflat-cover obstruction on $A_{12} = A_{l_1} \cap A_{l_2}$. When $r_{12} \ge 1$, the 2-cell atom $Q_{12}(-1)$ is a non-flat quadric of density $\le 3/4$, leaving at least $\frac{1}{8} 2^{d_{12}}$ outside-layer points in $(A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ that by [[S2403]] can only be covered at the 3-cell level by third pieces $l_3 \in H_{=E-1} \cup H_{=E-2}$. Because any $\operatorname{Ov}_4$-avoiding 3-cell $A_{123}$ must be an isotropic subflat of codimension $\ge r_{12}$ in $A_{12}$ ([[S2861]]), covering half of the quadric complement by $\operatorname{Ov}_4$-avoiding 3-cells requires at least $2^{r_{12}-3}$ distinct third pieces. Whenever $r_{12} \ge \lceil\log_2 M\rceil + 4$, no such isotropic cover can exist in a rank-$M$ decomposition, unconditionally forcing massive 4-way overlaps on $A_{12}$.

## Evidence

Proved in `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md` Section 4 (Theorem 4.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 29.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N13.md`): Overclaimed. Clause 1 holds. Clause 2's $\operatorname{Ov}_4$ mass and 4-tuple apply S2862 to $A_{123}$ without its dimension hypotheses; $U_{\le T_*}$ can absorb the forced quarter. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: neither is invoked in its proof (attacks/round36-referee/referee-N13.md); they reach it only through S2861, S2862.
- 2026-10-30 attacks/round36-referee/Z2-report.md: bounds $|A_{12}\cap\Lambda_k|$ by S2420(1), which stands; re-pointed to S4090.
- 2026-10-30 Mass bound and 4-tuple of clause 2 are unproved (attacks/round36-referee/referee-N13.md); the rest stands in S4154; attacks/round36-referee/Z8-report.md.
