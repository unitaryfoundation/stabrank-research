---
id: S3875
aliases: [S3875]
kind: theorem
title: additive layer capacity over pair hubs with integral full sum and 4-overlap inside the low slices
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3797, S3881]
related: [S3004, S3002, S2889]
proofs: [attacks/round35-repair/W2-E-note.md, attacks/round35-repair/W3-B-note.md#sec-5]
referees: [attacks/round37-referee/referee-R29.md]
superseded_by:
tags: [project-b, leader-pair, hub-absorption]
statement_sha: 350bcbccfb19562c
---

## Statement

In the setting of [[S3797]] with $e_{\mathrm{sh}}=0$ and $T_*=a_N-1+\lceil5k/2\rceil$, let $F_q=A_{l_{1,q}}\cap A_{l_{2,q}}$, $q=1,\dots,Q$, be flats of dimension at least $a_N-1+\lceil7k/2\rceil$. Suppose that for each $q$: $F_{\mathrm{full}}^{\mathrm{deep}}(F_q)=\{l_{1,q},l_{2,q}\}$; $g_{\mathrm{full},F_q}^{\mathrm{deep}}(x)\in R$ for all $x\in F_q$; and $F_q\cap\mathrm{Ov}_4(H_{\mathrm{deep}})\subseteq U_{\le T_*}(F_q)$. Then
$$h_{\bigcup_{q=1}^Q(F_q\cap\Lambda_k)}(k)\ \le\ \sum_{q=1}^Q|L(F_q)|\,D_k(T_*)\ \le\ Q\,M\,D_k(T_*).$$

## Description

Successor of S3004(2), with both hypotheses that the proof needs.

What was wrong. S3004(2) assumes core-regularity, that is, the hypotheses of S2883(2). Under those alone the conclusion is false: R12's phantom hub $F=\{x_1=x_2=0\}$ with null relation $\varpi^{-3}(\mathbf 1_{A_1}-\mathbf 1_{A_2}-\mathbf 1_{F+e_1}+\mathbf 1_{F+e_2})=0$, and each $\delta_x$ expanded in characters on an $r$-flat, has $U(F)=\emptyset$, $F\cap\Lambda_k\ne\emptyset$. The sealed parenthetical, that the 4-overlap containment implies core-regularity, is false as well: on $\varpi^{-3}(\mathbf 1_F+(-1)^{x_1}\mathbf 1_F-2\cdot\mathbf 1_{x_1=0})=0$ added to $\sum_x\delta_x$ the containment holds and $g=2\varpi^{-3}\notin R$ on $x_1=0$. The route never joined the two hypotheses. This card assumes both.

Proof. If $x\in F_q$ lies in three flats of $F_{\mathrm{prop}}^{\mathrm{deep}}(F_q)$, it lies in five deep flats, so in $\mathrm{Ov}_4(H_{\mathrm{deep}})$, so in $U_{\le T_*}(F_q)$. Thus $\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_q))\setminus U_{\le T_*}(F_q)=\emptyset$. Since $a_{\mathrm{full}}(F_q)\le4$, the threshold of [[S2883]](2) is met, and its last term vanishes: $h_{F_q\cap\Lambda_k}(k)\le|L(F_q)|D_k(T_*)$. The closure function $h$ is subadditive on unions.

What is not claimed. The sealed cutoff $T_*^{\mathrm{sub}}=\max(T_*+2,a_2-1+\lceil9k/2\rceil)$ and the closure statement $F_q\cap\Lambda_k\subseteq\mathrm{cl}_k(U(F_q))$ are not in S2883(2) as sealed. This card keeps S2883's cutoff and its capacity form. For a pair the depth bound is safe even after R12's remark on S2883(2): if the ratio $\bar\tau_{l_1}\tau_{l_2}$ takes two values on $F_q$ and the sum is $R$-valued, then $c_{l_j}\in\varpi^{-2}R$; if it takes one value, the sum is one phase. S2883(2)'s threshold is one below the proof of S0052 at $k=2$ only, and here the dimension hypothesis has room.

S3004(1) needs no successor: it is S3002(3) with the larger cutoff.

## Evidence

W2-E-note section 7. R12, note on S3004.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S3004(2).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: S2883(2) on a pair hub is S3881(i), as $\rho\le2$ and $d>T_*$; the rest was notation.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R29.md`): Correct. Live proof is W3-B note section 5: S3881(i) with $\rho\le2$; three proper flats plus the pair give $\mathrm{Ov}_4$, so the last term is empty. Subadditivity sums over $q$. S2883 is not needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
