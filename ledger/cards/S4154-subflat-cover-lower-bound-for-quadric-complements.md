---
id: S4154
aliases: [S4154]
kind: theorem
title: Exponential isotropic subflat-cover lower bound for non-flat quadric complements on deep intersections
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S2240, S2242, S2342, S2403, S2860, S4090, S4152]
assumes: []
concludes: []
related: [S2863, S2862, S4153]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round36-referee/referee-N13.md]
referees: [attacks/round36-referee/referee-N81.md]
superseded_by:
tags: [round36, quadric-complement, subflat-cover, symplectic-rank, isotropic-subflat]
lean:
statement_sha: 8a924235d1b26598
---

## Statement

In the setting of `S4152`, let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces with $r_{12} \ge 1$ on $A_{12}$ of dimension $d_{12} \ge T_* + \lceil\log_2(16|L|)\rceil$ with $2^{d_{12}} \ge 16\, D_k(d_{12})$. Put $S_{12} := (A_{12} \setminus Q_{12}(-1)) \setminus (\Lambda_k \cup U_{\le T_*})$ and $m := |H_{=E-1}| + |H_{=E-2}|$. Then:
1. **(Isotropic cover lower bound.)** Every non-empty flat $B = A_{12} \cap A_{l_3}$ ($l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$) with $|B \cap (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))| < \frac{1}{4}|B|$ is totally isotropic for $B_{\beta_{12}}$, with $\mathrm{codim}_{A_{12}}(B) \ge r_{12} + \gamma$ and $|B| \le 2^{d_{12} - r_{12} - \gamma}$. Consequently any collection $\mathcal{F}_{\mathrm{iso}}$ of such flats covering at least half of $S_{12}$ has
   $$|\mathcal{F}_{\mathrm{iso}}| \ge 2^{r_{12} - 3} \qquad \bigl(\text{and } |\mathcal{F}_{\mathrm{iso}}| \ge 2^{r_{12} - 1} \text{ when } \ell_{12} \text{ is non-constant on } A_{12}\bigr).$$
2. **(Union bound and cover by low-codimension flats and overlaps.)** Partition $H_{=E-1} \cup H_{=E-2} = \mathcal{I}_{12}^{\ge r_{12}} \sqcup \mathcal{I}_{12}^{< r_{12}}$ according to whether $A_{123}$ is empty or $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}$, or not. Then
   $$\Bigl|\bigcup_{l_3 \in \mathcal{I}_{12}^{\ge r_{12}}} \bigl(C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}\bigr)\Bigr| \le m\, 2^{d_{12} - r_{12}}.$$
   Whenever $m \le 2^{r_{12} - 4}$, at least half of $S_{12}$ is covered by $\operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in \mathcal{I}_{12}^{< r_{12}}} A_{123}$.

## Description

Corrected form of S2863: its last display and last clause are dropped. Sealed clause 2 also claims $|(A_{12} \cap \operatorname{Ov}_4(H_{\mathrm{deep}})) \setminus (\Lambda_k \cup U_{\le T_*})| \ge \frac{1}{16 m} 2^{d_{12}}$ and a 4-tuple $J$ with $\mathrm{codim}_{A_{12}}(A_J) \le 2\lceil\log_2 M\rceil + 6$. The route gets them by applying S2862 on $A_{123}$ without its dimension hypotheses, and $U_{\le T_*}$ can absorb the forced quarter of a small $A_{123}$. Those claims are unproved, not refuted: `attacks/round36-referee/referee-N13.md` records that with the extra hypothesis $|A_{123} \cap (\Lambda_k \cup U_{\le T_*})| \le \frac{1}{8}|A_{123}|$ for the chosen $l_3$ they follow, and that it found no counterexample without it. No live card needs them.

The hypothesis $m \le 2^{r_{12} - 4}$ is the sealed $r_{12} \ge \lceil\log_2 m\rceil + 4$, also read at $m = 0$. The clause about S2862 is gone, so S2862 is not used.

Proof of (1). By S4152, $B \setminus (C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}) = B \cap (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))$, so S4152(3) applies. For the count, S2860(1) and S4090(1) bound $|S_{12}|$. If $\ell_{12} \equiv 0$ and $r_{12} \ge 2$: $|S_{12}| \ge (\frac{3}{8} - \frac{1}{8}) 2^{d_{12}}$, which gives $2^{r_{12} - 3}$. If $r_{12} = 1$: $S_{12} \ne \emptyset$ and $|\mathcal{F}_{\mathrm{iso}}| \ge 1$. If $\ell_{12} \equiv 1$: $Q_{12}(-1) = \emptyset$, easier. If $\ell_{12}$ is non-constant: $|S_{12}| \ge \frac{1}{2} 2^{d_{12}}$ and $|B| \le 2^{d_{12} - r_{12} - 1}$, which gives $2^{r_{12} - 1}$.

Proof of (2). The union bound is $|A_{123}| \le 2^{d_{12} - r_{12}}$. In all cases $|S_{12}| \ge \frac{1}{8} 2^{d_{12}}$, so under $m \le 2^{r_{12} - 4}$ those 3-cells hold at most half of $S_{12}$. By S2242(2) and S2403(2), a point of $S_{12}$ outside $\operatorname{Ov}_4(H_{\mathrm{deep}})$ lies in a 3-cell with $l_3 \in H_{=E-1} \cup H_{=E-2}$.

`uses`: S2140, S2400, S2401, S2402 are never invoked.

## Evidence

Route 29 Theorem 4.1. Clauses that stand: `attacks/round36-referee/referee-N13.md`, sections 2 and 4.

## History

- 2026-10-30 created in round 36 by agent Z8 as the corrected form of S2863.
- 2026-10-30 Created as corrected S2863: unproved mass bound and 4-tuple dropped; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N81.md`): Correct. $|S_{12}|\ge\frac18 2^{d_{12}}$ in all cases of $\ell_{12}$; counts $2^{r_{12}-3}$, $2^{r_{12}-1}$ and the half-cover check, including $r_{12}=1$ and $m=0$. No false clause remains. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
