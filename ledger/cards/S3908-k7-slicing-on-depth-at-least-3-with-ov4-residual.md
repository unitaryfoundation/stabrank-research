---
id: S3908
aliases: [S3908]
kind: theorem
title: Layer slicing at k = 7 on pieces of depth at least 3 with the 4-overlap residual
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S3000, S3621]
assumes: []
concludes: []
related: [S3101, S3102, S3931, S3934, S3641]
proofs: [attacks/round35-repair/W2-G-note.md#sec-4]
referees: [attacks/round36-referee/referee-N105.md]
superseded_by:
tags: [dicke-layer, k7, zero-crosstalk, 4-overlap, successor]
lean:
statement_sha: f9ededb7a9626179
---

## Statement

Let $n\ge7$ and let $\mathbf 1_{\Lambda_7}=\sum_{l\in I}c_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)$. Let $T\ge31$ be an integer, take $L,H,U_{\le T}$ at cutoff $T$ as in S2240, and put $H_{\ge3}=\{l\in H:-v_\varpi(c_l)\ge3\}$. Then, with $S^{\ge7}=\{x\in S:|x|\ge7\}$, $D_7$ as in S0041 and $h$ the Hilbert function of S0047,
$$\binom n7\le\Big(|L|+2\binom{|H_{\ge3}|}3\Big)D_7(T)+h_{(\mathrm{Ov}_4(H_{\ge3})\setminus U_{\le T})^{\ge7}}(7).$$

## Description

Successor of S3101(1) and of S3102(2). By monotonicity of $h$ the residual may be enlarged to $\mathcal E_4^{\mathrm{cut}}(H)=(\mathrm{Ov}_3(H_{\ge3})\cap\mathrm{Ov}_4(H_{\ge1}))\setminus U_{\le T}$, which is S3102(2) at $T=T_*^{(2)}=\lceil\log_2\binom n7\rceil+24$.

What was wrong with S3101. It pairs $H_{\mathrm{deep}}=H_{\ge3}$ with $T_*=a_N+17$, while S0052 at depth $4$ needs $a_N+24$ (R15, R16). With S3621 the mismatch goes away: depth $4$ needs dimension $\ge32$, so $T=a_N+17$ is covered once $a_N\ge14$, that is for $n\ge16$. So sealed S3101(1) holds for $n\ge16$, with low cells read by ambient flat, which only shrinks the low family. Clause 2 of S3101 speaks of "a fraction of $\Lambda_7$": what is forced is the Hilbert count, not the layer count. Clause 3's "$=\Omega_\delta(n^{2.333\dots})$" drops the logarithm.

Consequences, all arithmetic. If $M=o((n/\log n)^{7/3})$ at $T=O(\log n)$, the last term is at least $(1-o(1))\binom n7$. If it is at most $(1-\delta)\binom n7$ then $M^3D_7(T)\ge\frac\delta2\binom n7$.

Proof. S3000(2) at $e_{\mathrm{sh}}=2$ gives a web of depth $\le4$ on flats of dimension $>T$, equal to $\mathbf 1_{\Lambda_7}$ off the at most $2\binom{|H_{\ge3}|}3$ ambient-low flats, $U_{\le T}$ and $\mathrm{Ov}_4(H_{\ge3})\setminus U_{\le T}$. Apply S3621(2) with $a=7$.

Overlap. S3931 at $e_{\mathrm{cut}}=2$ and S3934 of W2-H have the same budget with the smaller residual $\mathcal O(d)$, and the full Hilbert count. This card keeps $\mathrm{Ov}_4(H_{\ge3})$ and counts only weight $\ge7$. If the coordinator prefers one card, keep S3931 and add the upward refinement there. S3625, S3641 move the same mechanism one level up, to 4-cells and $\mathrm{Ov}_5$.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, sections 0 and 4. R11's check of the S3000(2) pairing in `attacks/round35-repair/referee-R11.md`. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3101(1), S3102(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N105.md`): Correct. S3000(2) at $e_{\mathrm{sh}}=2$ gives a depth-4 web on flats of dimension $\ge32$, exact off the three sets; F4 from S3621(2) at $a=7$ and subadditivity give the sealed display. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
