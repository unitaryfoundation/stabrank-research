---
id: S3912
aliases: [S3912]
kind: theorem
title: Leader-pair layer slicing at k = 7 on pieces of depth at least 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S3000, S3621, S3908, S4080]
assumes: []
concludes: []
related: [S3106, S2803, S2805, S3644]
proofs: [attacks/round35-repair/W2-G-note.md#sec-4]
referees: [attacks/round37-referee/referee-R20.md]
superseded_by:
tags: [dicke-layer, k7, leader-pair-absorption, successor]
lean:
statement_sha: 80919fac190b8b68
---

## Statement

In the setting of S3908, fix an integer $d_2\ge T$. Let $\mathcal P_{\mathrm{lo}}$ and $\mathcal P_{\mathrm{hi}}$ be the sets of pairs $\{l_1,l_2\}\subseteq H_{\ge3}$ with $-v_\varpi(c_{l_1})=-v_\varpi(c_{l_2})$ and, respectively, $\dim(A_{l_1}\cap A_{l_2})\le d_2$ and $>d_2$. For a pair let $m_{\mathrm{lo}}(l_1,l_2)$ be the number of $l_3\in H_{\ge3}$ of smaller depth such that $Q=\{l_1,l_2,l_3\}$ has $\Omega_{Q,a}^\circ\ne\emptyset$ and $\dim A_{Q,a}\le T$ for some $a$, in the notation of S3000 at $e_{\mathrm{sh}}=2$. Then
$$\binom n7\le|L|D_7(T)+|\mathcal P_{\mathrm{lo}}|D_7(d_2)+\Big(\sum_{\{l_1,l_2\}\in\mathcal P_{\mathrm{hi}}}2m_{\mathrm{lo}}(l_1,l_2)\Big)D_7(T)+h_{(\mathrm{Ov}_4(H_{\ge3})\setminus U_{\le T})^{\ge7}}(7).$$

## Description

Successor of S3106(1).

What was wrong with S3106. $H_{\mathrm{deep}}$ is undefined there. Read as $H_{\ge3}$, the route's proof at $T_*=a_N+17$ leaves defects at points with two $H_{\ge3}$ pieces and shallow further pieces (S2669 $\mathcal E_2$). And sealed S2805(2) has extra terms. Hilbert count was read as layer count (R16).

What changed. The web is that of S3000(2) at $e_{\mathrm{sh}}=2$, closed by S3621(2) with $a=7$. So $T\ge31$ suffices, which covers $a_N+17$ for $n\ge16$. With that web the depth-1,2 defects do not occur: pieces of depth $\le2$ are shallow at $e_{\mathrm{sh}}=2$. Low is read by ambient flat, which only shrinks $m_{\mathrm{lo}}$ against the sealed hull reading. Note $\mathrm{Ov}_4(H_{\ge3})$ is unchanged, so this is S3106(1) with the definition supplied. R16's alternative, $H_{\mathrm{deep}}=\{v_\varpi\le-1\}$, is not needed.

Proof. Run S3908 and cover the ambient-low atoms differently: leaders of equal depth by S2401(1); an atom on a pair in $\mathcal P_{\mathrm{lo}}$ lies in that pair flat; on $\mathcal P_{\mathrm{hi}}$ it lies in $A_{Q,a}$, at most two per $l_3$.

Consequence, S3106(2), arithmetic. If $M\le\binom n7$, $\sum_{\mathcal P_{\mathrm{hi}}}m_{\mathrm{lo}}\le C'M^2$ and the last term is at most $(1-\delta)\binom n7$, take $T=O(\log n)$ and $d_2=T+\lceil\log_2M\rceil+2$; then $M=\Omega_{\delta,C'}((n/\log n)^{7/2})$. The hypothesis on $\sum m_{\mathrm{lo}}$ is open. Compare S3644, the quadratic budget at general $k$.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 4. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3106.
- 2026-10-30 attacks/round36-referee/Z1-report.md: leaders of equal depth, S4080(1).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R20.md`): Correct. S3000(2) web at $e_{\mathrm{sh}}=2$ plus F4 from S3621(2) gives $\binom n7\le h_{Z^{\ge7}}(7)$. Every ambient-low atom has an equal-depth leader pair (S4080(1)); cover by pair flat or by at most two $A_{Q,a}$ per $l_3$. 
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
