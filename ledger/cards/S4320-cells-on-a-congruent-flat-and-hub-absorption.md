---
id: S4320
aliases: [S4320]
kind: theorem
title: Cells on a flat with congruent full sector - one proper piece is empty, two proper pieces cancel, pair and triple hubs jump to Ov_5 and Ov_6
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2880, S3797, S3885, S3886, S3870]
assumes: []
concludes: []
related: [S3025, S3881, S3882, S4119, S4321, S4322, S4325]
proofs: [attacks/round38-prove/P01-note.md#S4320]
referees: [attacks/round38-prove/referee-Q01.md]
superseded_by:
tags: [Dicke, pair-hub, triple-hub, subflat-closure, round38]
lean:
statement_sha: b8e62e069f167588
---

## Statement

In the setting and notation of [[S3797]] and [[S2880]], let $F\subseteq\mathbb F_2^n$ be an affine flat of dimension $d>T_*$, let $s_{\mathrm{deep}}=|F_{\mathrm{full}}^{\mathrm{deep}}(F)|$, and suppose $g_{\mathrm{full},F}^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in F$. For $x\in F\setminus U_{\le T_*}(F)$ put $J(x)=T_{\mathrm{deep}}(x)\cap F_{\mathrm{prop}}^{\mathrm{deep}}(F)$. Then:

1. $T_{\mathrm{deep}}(x)=F_{\mathrm{full}}^{\mathrm{deep}}(F)\sqcup J(x)$.
2. $|J(x)|\ne1$. So for every $l\in F_{\mathrm{prop}}^{\mathrm{deep}}(F)$, $\big(F\cap C^{\mathrm{deep}}_{F_{\mathrm{full}}^{\mathrm{deep}}(F)\sqcup\{l\}}\big)\setminus U_{\le T_*}(F)=\emptyset$.
3. If $J(x)=\{l,l'\}$, then $e_l=e_{l'}$, and if $e_l\ge e_{\mathrm{sh}}+3$ then $\tau_l(x)=-\tau_{l'}(x)$.
4. Every point of $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ has $|J(x)|\ge3$ and $|T_{\mathrm{deep}}(x)|\ge s_{\mathrm{deep}}+3$.

The congruence holds in each of the regimes (a)-(d) of [[S3885]]. In those regimes $|F\cap\Lambda_k|\le|L(F)|D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)\le(M-s_{\mathrm{deep}})D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)$. If $F=A_T$ for $T\subseteq H_{\mathrm{deep}}$, then $s_{\mathrm{deep}}\ge|T|$, so $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ lies in $\mathrm{Ov}_5(H_{\mathrm{deep}})$ for $|T|=2$ and in $\mathrm{Ov}_6(H_{\mathrm{deep}})$ for $|T|=3$.

## Description

Successor of clauses (1), (2) of S3025, on the regimes that have a proof. S3025 defines hub-regular through "$d$ satisfies S3023(2) or S3024(2)". Read as the hypothesis of S3024(2), that is false (X2's Example E' gives $66\le0$); read as thresholds, it admits S3023(2b) and the $k=2$ branches, where no proof exists. The inequality and the containment are S3885. What this card adds are the cell sentences of S3025, and they need only the congruence: no rank bound and no dimension regime.

Proof: off $U_{\le T_*}(F)$ every active piece has $\dim(A_l\cap F)>T_*$, so $\mathbf 1_{\Lambda_k}(x)$ is shallow terms, plus $g$, plus the proper sum over $J(x)$. Hence that proper sum lies in $\varpi^{-e_{\mathrm{sh}}}R$, and valuations give 2 and 3. Clause 3 uses the normalization $u_l\equiv1\pmod{\varpi^3}$.

"Absorbed" in S3025(1) means clauses 3 and 4: such a point is off $\mathrm{Ov}_3$ of the proper web. The case $J(x)=\emptyset$ is not empty in general; it is just off $\mathrm{Ov}_3$ of the proper web.

The congruence cannot be dropped from clause 2: a null triple $c\mathbf 1_E$, $-c(-1)^y\mathbf 1_E$, $-2c\mathbf 1_{E\cap\{y=1\}}$ has a realized 3-cell on $F=E$ exactly where the congruence fails.

## Evidence

`attacks/round38-prove/P01-note.md`, sections S3025 and S4320.

## History

- 2026-10-31 created in round 38 by agent P01 as successor of S3025(1), (2).
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q01.md`): Minor. Clause 2's second sentence was false as first written; repaired before sealing by intersecting with $F$, as the referee wrote out.
- 2026-10-31 attacks/round38-prove/P01-report.md: successor of S3025(1), (2) on the regimes of S3885.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
