---
id: S3879
aliases: [S3879]
kind: theorem
title: hull-form layer slicing inequality off high parity hulls
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3000, S3870, S3878]
related: [S2802, S2805, S3876]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md#thm-31, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round37-referee/referee-R29.md]
superseded_by:
tags: [project-b, layer-slicing, ov3]
statement_sha: f96b5d72c26d716d
---

## Statement

In the setting of [[S3878]], let $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$ with $a_N=\lceil\log_2\binom nk\rceil$. For all subsets $E_3\supseteq\mathrm{Ov}_3^{\mathrm{lo}}\setminus U_{\le T_*}$ and $E_4\supseteq\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$ of $\mathbb F_2^n$,
$$\binom nk\ \le\ |L|\,D_k(T_*)+h_{E_3}(k)+h_{E_4}(k).$$
In particular, if $\mathcal F$ is the set of inclusion-maximal flats among the $F_*(T,a)$ of dimension $\le T_*$, then
$$\binom nk\ \le\ \bigl(|L|+|\mathcal F|\bigr)D_k(T_*)+h_{\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k).$$

## Description

Route 26 Theorem 3.1(2). Successor of S2802(2) and S2802(3), and the citation for every card that uses S2802 for the slicing inequality.

What was wrong with S2802. Clause 2 concludes that $\Omega_{T,a}^\circ=\emptyset$ whenever $\dim F_*(T,a)>T_*$, and $\dim F_*(T)\le T_*+1$ for every realized deep 3-cell. Clause 3 is a set containment of $\Lambda_k$ in low flats, low hulls and $\mathrm{Ov}_4$. Both are false. W2-E-note section 9 adds a null relation to a decomposition and gets a deep 3-cell with in-layer hull of dimension $n-2$ and depth as large as wanted. The route proves neither clause: it says only that a high slice needs no cover in the closure argument, which is the Statement here. The sealed step applies S0052 to a function on one hull with no global identity behind it (R11); this is the S3261 defect. Its arithmetic is wrong too: from $e_{\mathrm{sh}}\le T_*-1$ one gets $d_*-(e_{\mathrm{sh}}+2)\ge0$, not $\ge a_2-2$. And S2344 does not forbid the cell sum from vanishing.

Proof. Every slice in the ambient-low locus of [[S3000]] has $\dim A_{T,a}\le T_*$, so $\dim F_*(T,a)\le T_*$ because $F_*(T,a)\subseteq A_{T,a}$. Hence $\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}},T_*)\setminus U_{\le T_*}\subseteq\mathrm{Ov}_3^{\mathrm{lo}}\setminus U_{\le T_*}\subseteq E_3$, and [[S3000]](3) applies. The second display takes $E_3=\bigcup\mathcal F$, $E_4$ the full set, $h_F(k)=D_k(\dim F)$ and subadditivity. Directly: [[S3878]] gives $\widetilde G$ with $\mathrm{supp}(\mathbf 1_{\Lambda_k}-\widetilde G)$ in the cover, and the pairing of route 04 Theorem 4.2 at depth $e_{\mathrm{sh}}+2$ closes.

Conditions for citing it. $E_3,E_4$ are subsets of $\mathbb F_2^n$ and must contain the off-layer points of the two loci (R11). $h_{\mathrm{Ov}_4\setminus U_{\le T_*}}(k)$ cannot be replaced by $|\mathrm{Ov}_4\cap\Lambda_k|$. In particular the last term of sealed S2805(2) is not licensed by this card.

[[S3000]](3) is stronger: it has fewer points to cover. This card is kept for the dependents' hull language.

## Evidence

W2-E-note section 9. Route 26 Theorem 3.1(2), proof line 198. `attacks/round24-k5/07-referee-04.md` section 2.1 for the threshold.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2802(2), (3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R29.md`): Correct. $F_*(T,a)\subseteq A_{T,a}$ gives $\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}\subseteq\mathrm{Ov}_3^{\mathrm{lo}}$, so S3000(3) applies to any $E_3,E_4$. Second display: maximal hulls and $h_F(k)\le D_k(T_*)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
