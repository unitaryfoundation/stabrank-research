---
id: S4321
aliases: [S4321]
kind: theorem
title: High leader pair with a realized third piece - regular pair hub or a proper piece of low relative codimension
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2620, S2880, S3797, S3870, S3881, S3885, S4040, S4080]
assumes: []
concludes: []
related: [S3025, S3874, S4320]
proofs: [attacks/round38-prove/P01-note.md#S4321]
referees: [attacks/round38-prove/referee-Q01.md]
superseded_by:
tags: [Dicke, leader-pair, pair-hub, bad-locus, round38]
lean:
statement_sha: 3a61923ab64dd7b3
---

## Statement

In the setting of [[S3797]], [[S2880]] and [[S3870]], at the same $T_*$ and $e_{\mathrm{sh}}$, let $\{l_1,l_2\}$ be a leader pair with $\mathcal T_3(l_1,l_2)\ne\emptyset$, let $F=A_{12}$, $d=\dim F$, and suppose $d>T_*+\lceil\log_2M\rceil+5$. Then at least one of the following holds:

(a) $g_{\mathrm{full},F}^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in F$ and $\dim_{\mathbb Q(i)}\mathrm{span}\{\tau_l|_F:l\in F_{\mathrm{full}}^{\mathrm{deep}}(F)\}\le3$, so $F$ is in regime (b) of [[S3885]];

(b) there is $l\in F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ with $\mathrm{codim}_F(A_l\cap F)\le\lceil\log_2M\rceil+4$, and then $|F_{\mathrm{full}}^{\mathrm{deep}}(A_l\cap F)|\ge3$.

Moreover, the bad locus $B_{\mathrm{full}}^{\mathrm{bad}}(F)$ is empty or has at least $2^{d-3}$ points.

## Description

Successor of clause (3) of S3025. $\mathcal P_{\mathrm{lead}}$ of the refuted S2803 is read as the leader pairs of S3870 with a realized third piece. The route's proof covers only $s_{\mathrm{deep}}=2$; at $s_{\mathrm{deep}}=3$ it takes $l_3'$ in the full sector, which is not the sealed (b). X2 proposed the repair written out here.

Proof. A realized 3-cell point $x_0$ lies in every full piece, so $s_{\mathrm{deep}}\in\{2,3\}$, and S4080(1) gives $e_{l_1}=e_{l_2}>e_{l_3}$ when the third piece is full. The point of the proof is that the degree of the bad locus is not the $A\le6$ of S3880 at $s_{\mathrm{deep}}=3$. A valuation analysis in the gap $\delta=e_{l_1}-e_{l_3}$ shows that a good point forces $W=\tau_{l_2}/\tau_{l_1}$ into a fixed value or a fixed parity class, and that whenever this fails on all of $F$ the bad locus contains a non-empty set of degree $\le3$. Otherwise the two ratios depend on at most two bits of total degree $\le3$. If (b) fails, S4040 bounds the bad locus by $2^{d-5}$, so it is empty, and S3881(i) or (ii) applies.

The hypothesis $\mathcal T_3\ne\emptyset$ is what bounds $\rho$. Under (a), S4320 gives the cost $(M-2)D_k(T_*)$ and the jump to $\mathrm{Ov}_5(H_{\mathrm{deep}})$.

## Evidence

`attacks/round38-prove/P01-note.md`, section S4321. `attacks/round35-repair/referee-X2.md`, section S3025.

## History

- 2026-10-31 created in round 38 by agent P01 as successor of S3025(3).
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q01.md`): Correct. Step 2 rechecked at $s=2$ and $\delta\ge3$, $\delta=2$, $\delta=1$ with $n_1=2$, $n_1\ge3$. Constants give $\lvert B\rvert\le2^{d-5}<2^{d-3}$, so $B=\emptyset$. S3881(i),(ii) hold at $k=2$. |
- 2026-10-31 attacks/round38-prove/P01-report.md: successor of S3025(3), with X2's repair at $s_{\mathrm{deep}}=3$ written out.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
