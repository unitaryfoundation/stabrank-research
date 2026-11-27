---
id: S4022
aliases: [S4022]
kind: theorem
title: Downward cutoffs with deep exponents and hull-dimension pruning of deep cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010, S4011, S4015, S4018, S4021]
assumes: []
concludes: []
related: [S3204, S2422, S2783]
proofs: [attacks/round35-repair/W2-L-note.md#s4022, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-51]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, downward-induction, layer-cell-hull, deep-cell]
lean:
statement_sha: 60cd1399f5b47770
---

## Statement

In the setting of [[S4010]], put $b_{\mathrm{deep}}(1):=0$, $b_{\mathrm{deep}}(2):=2$, $b_{\mathrm{deep}}(3):=3$, $b_{\mathrm{deep}}(4):=6$, and $b_{\mathrm{deep}}(m):=\lceil b^*(m)\rceil$ for $m\ge5$. Fix $\mu_0\ge1$ and define
$$d_{\mathrm{cut}}(\mu_0+1):=T_*,\qquad d_{\mathrm{cut}}(m):=d_{\mathrm{cut}}(m+1)+b_{\mathrm{deep}}(m)+\lceil\log_2M\rceil+1\quad(1\le m\le\mu_0).$$
Let $T\subseteq H_{\mathrm{deep}}$ with $m=|T|\le\mu_0$ and $\Omega_T^\circ\ne\emptyset$, and suppose $\dim(F_*(T)\cap A_l)\le d_{\mathrm{cut}}(m+1)$ for every $l\in H\setminus T$ with $F_*(T)\cap A_l\not\subseteq U_{\le T_*}$. Then
$$d_*(T)\le\max\Big(d_{\mathrm{cut}}(m),\ d^+\big(b_{\mathrm{deep}}(m),k-r_1(T)\big)-1\Big).$$

## Description

Route 46 Theorem 5.1(2)(a). Explicitly $d_{\mathrm{cut}}(1)=T_*+\sum_{j\le\mu_0}b_{\mathrm{deep}}(j)+\mu_0(\lceil\log_2M\rceil+1)$, and the cumulative exponent is $0,2,5,11$ at $\mu_0=1,2,3,4$, against $9,18,30$ in S2422 and $2,8,17$ in S2783 at $\mu_0=2,3,4$. The route's refinements $4$ and $9$ at $\delta\ge2$ hold only if every 3-cell (and 4-cell) in the recursion has $\delta\ge2$; they are not stated.

What was wrong with S3204. Clause 2's sums are right but rest on S3202, S3203 as sealed, cite "S2783(4)", which does not exist, and take $\mu_0\in\{2,3,4\}$ for a maximum over realized cells, which can exceed $4$ (six pieces $\pm\frac12$ on one flat). The terminal caps needed no puncture of any kind on $F_*(T)$; S4023 and S4024 are the correct forms. Clause 1's third bullet ("contradicting $\Lambda_k$-capture") is false: survivors may lie in $U_{\le T_*}$ (R19's example at $k=1$, $n=9$). It has no successor. Its first two bullets are linear algebra (S3800; the route's Stage 1 is S2784(1) on $A_T$).

The route's Stage 2 punctures are by $H_{\mathrm{deep}}$ only. Here all of $H\setminus T$ counts, since a shallow high piece also spoils $g_T^H=\mathbf 1_{\Lambda_k}$.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4022.
- `attacks/round35-repair/referee-R19.md`, S3204.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3204 clause 2.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. $b_{\mathrm{deep}}(m)$ is a cell exponent on $F_*(T)$; S4015 gives $>2^{d_*-b-1}$ punctures, the union bound gives $<M2^{d_{\mathrm{cut}}(m+1)}$; the two contradict. Strictness uses $T\ne\emptyset$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
