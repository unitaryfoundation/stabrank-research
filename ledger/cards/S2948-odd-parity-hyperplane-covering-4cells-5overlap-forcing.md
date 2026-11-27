---
id: S2948
aliases: [S2948]
slug: odd-parity-hyperplane-covering-4cells-5overlap-forcing
kind: theorem
title: Odd-parity hyperplane covering on deep 4-cells and 5-overlap density forcing
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2240, S2342, S2404, S2941, S2943, S4122]
assumes: []
concludes: []
related: [S2108, S2149, S2804]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R08.md]
tags: [odd-parity-hyperplane, deep-4-cell, ov5, ov6, density-forcing, round31, wave3]
statement_sha: 90ab239dc98d0f71
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be an equi-valuation 4-tuple ($e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{sh}} + 3$) with $d_T := \dim A_T \ge T_*^{(4)} + \lceil\log_2(8|L|+1)\rceil + 1$ such that the linear parity sum $L_T(x) := \sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \bmod 2$ is non-constant on $A_T$, and define the odd-parity affine hyperplane
$$H_T^{\mathrm{odd}} := \big\{x \in A_T : \tilde{\lambda}_{l_1}(x) + \tilde{\lambda}_{l_2}(x) + \tilde{\lambda}_{l_3}(x) + \tilde{\lambda}_{l_4}(x) \equiv 1 \pmod 2\big\}, \qquad \dim H_T^{\mathrm{odd}} = d_T - 1.$$
Then:

1. (**Exact valuation $-(e-1)$ and 4-cell emptiness on $H_T^{\mathrm{odd}}$**) By `S2683`(1), at every $x \in H_T^{\mathrm{odd}}$, the 4-term sum $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x)$ satisfies $\varpi^e \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \equiv i\varpi \pmod{\varpi^2 R}$, hence has exact $\varpi$-valuation $-(e - 1) \le -(e_{\mathrm{sh}} + 2) < -e_{\mathrm{sh}}$ everywhere on $H_T^{\mathrm{odd}}$. Consequently:
   - $H_T^{\mathrm{odd}} \cap \Omega_T^\circ = \emptyset$ (no 4-cell points exist on $H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$);
   - Every point $x \in H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$ must be punctured by at least one fifth deep piece $l_5 \in H_{\mathrm{deep}} \setminus T$, so
     $$H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}} \;\subseteq\; H_T^{\mathrm{odd}} \cap \mathrm{Ov}_5(H_{\mathrm{deep}}) = \bigcup_{l_5 \in H_{\mathrm{deep}} \setminus T} \big(H_T^{\mathrm{odd}} \cap A_{l_5}\big);$$
   - On any 5-cell $T \cup \{l_5\}$ meeting $H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$ with $e_{l_5} \le e$, cancellation of the $-(e-1)$ valuation requires $e_{l_5} = e - 1$.

2. (**5-overlap and 6-overlap covering dichotomy on $H_T^{\mathrm{odd}}$**) For each $l_5 \in H_{= e - 1}$, let $S_{l_5} := H_T^{\mathrm{odd}} \cap A_{l_5}$ and $c^{\mathrm{odd}}(l_5) := \mathrm{codim}_{H_T^{\mathrm{odd}}}(S_{l_5})$. If all 5-cells meeting $H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$ have $e_{l_5} \le e$, then
   $$\sum_{l_5 \in H_{= e - 1} : S_{l_5} \ne \emptyset} 2^{-c^{\mathrm{odd}}(l_5)} \;\ge\; \frac{7}{8} - \frac{\big|H_T^{\mathrm{odd}} \cap \mathrm{Ov}_6(H_{\mathrm{deep}})\big|}{2^{d_T - 1}}.$$
   In particular, either $|H_T^{\mathrm{odd}} \cap \mathrm{Ov}_6(H_{\mathrm{deep}})| \ge \frac{3}{8} 2^{d_T - 1}$, or there exists $l_5 \in H_{= e - 1}$ with $\dim(A_T \cap A_{l_5}) \ge d_T - \lceil\log_2|H_{= e-1}|\rceil - 2$; and if $H_T^{\mathrm{odd}} \cap \mathrm{Ov}_6(H_{\mathrm{deep}}) = \emptyset$, the non-empty subflats $\{S_{l_5}\}_{l_5 \in H_{= e-1}}$ are pairwise disjoint in $H_T^{\mathrm{odd}}$.

## Description

Extends the odd-parity hyperplane covering law `S2804` from equal-depth pairs to equi-valuation 4-tuples $T \in \binom{H_{\mathrm{deep}}}{4}$. On the odd linear-parity hyperplane $H_T^{\mathrm{odd}} \subset A_T$, the 4-term sum has exact valuation $-(e-1)$ everywhere, prohibiting any 4-cell points on $H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}}$ and forcing $H_T^{\mathrm{odd}} \setminus U_{\le T_*^{(4)}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 5, Theorem 5.2).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Correct. (1) is S2683(1) plus the ultrametric; (2) rechecked directly: $U$ covers under $\frac18$ of $H_T^{\mathrm{odd}}$, then every remaining point off $\mathrm{Ov}_6$ lies in some $S_{l_5}$. |
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2804 edge dropped; (1) is S2683(1) and S2240(1) off $U$; (2) is R08's direct count, with $|L|$ in the hypothesis, so X1's E4 does not reach it.
- 2026-10-30 Round 36: needs S2683 (1), which stands; re-pointed to S4122; attacks/round36-referee/Z5-report.md.
- 2026-10-30 (1) is S2683(1) and S2240(1), (2) a direct count (R08); no closure; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
