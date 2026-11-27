---
id: S3876
aliases: [S3876]
kind: theorem
title: ambient-refined layer slicing inequality with pair and hull covers
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3000, S3870, S4080]
related: [S3005, S2805]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md#thm-71, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N92.md]
superseded_by:
tags: [project-b, fixed-k, layer-slicing]
statement_sha: 430f8b3b4ff8a5a3
---

## Statement

In the setting of [[S3870]], let $e_{\mathrm{sh}}=0$, $a_N=\lceil\log_2\binom nk\rceil$, $T_*=a_N-1+\lceil5k/2\rceil$, and let $d_2^*\ge0$ be an integer. Let $\mathcal S$ be the set of pairs $(T,a)$ with $T\in\binom{H_{\mathrm{deep}}}3$, $\Omega_{T,a}^\circ\ne\emptyset$, $\dim A_{T,a}\le T_*$. For $(T,a)\in\mathcal S$ let $A_{12}(T)$ be the intersection of the two flats of the leader pair of $T$. Let $\mathcal P$ be the set of inclusion-maximal flats among $\{A_{12}(T):(T,a)\in\mathcal S,\ \dim A_{12}(T)\le d_2^*\}$, and $\mathcal J$ the set of inclusion-maximal flats among $\{\mathrm{aff}_{\mathbb F_2}(\Omega_{T,a}^\circ):(T,a)\in\mathcal S,\ \dim A_{12}(T)>d_2^*\}$. Then
$$\binom nk\ \le\ |L|\,D_k(T_*)+|\mathcal P|\,D_k(d_2^*)+|\mathcal J|\,D_k(T_*)+h_{\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k).$$

## Description

Successor of S3005(1), with the exclusion clause removed.

What was wrong. The sealed family $\mathcal T_{\mathrm{amb\text{-}jump}}^{\max}$ leaves out cells "already eliminated" by S3001(2) or S3004, and the sealed inequality has no term for them. By the route's own account S3004 costs $\sum_q|L(F_q)|D_k(T_*^{\mathrm{sub}})>0$, S3004(2) is false as sealed, and the eliminations of S3001(2)(b),(c) are not simultaneous with one web (R12). The sealed $a_2$ is $a_N$ here. Every surviving slice stays in the inequality. Any exclusion must be paid for: add the term of S3875 for the hubs removed.

Proof. Each slice with $(T,a)\in\mathcal S$ lies in $\mathrm{aff}_{\mathbb F_2}(\Omega_{T,a}^\circ)\subseteq A_{T,a}$, of dimension $\le T_*$, and in $A_{12}(T)$. So $E:=\bigcup\mathcal P\cup\bigcup\mathcal J$ contains $\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}},T_*)\setminus U_{\le T_*}$ as a subset of $\mathbb F_2^n$. Apply [[S3000]](3) with $E_{\mathrm{ov},3}^{\mathrm{amb\text{-}lo}}=E$ and $E_{\mathrm{ov},4}=\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$, and subadditivity with $h_F(k)=D_k(\dim F)$. The leader pair exists by [[S2401]](1).

Condition from R11 on S3000: the covers must contain the full sets in $\mathbb F_2^n$, off-layer points included, because the pairing behind S3000(3) needs $\mathrm{supp}(\mathbf 1_{\Lambda_k}-\widetilde G)$ in the cover. That holds here: the hulls are of the full slices, not of their in-layer parts, and the last term is $h$ of the full set. Bounding that term by an in-layer count is not allowed.

S2803(1) is not needed; the containment in $A_{12}$ is immediate. For $M=\chi(D^n_k)$ a decomposition with $c_l\in\mathbb Q(i)$ exists (S3870).

## Evidence

W2-E-note section 8. Route 36 Theorem 7.1(1), proof line 271. R11, section on the S3000(2) pairing.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S3005(1).
- 2026-10-30 attacks/round36-referee/Z1-report.md: leader pair exists by S4080(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N92.md`): Minor. Direct use of S3000(3), checked to S4170. S3000 needs $k\ge2$; the sealed setting allows $k=1$, repaired in note 3 by a direct pairing. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
