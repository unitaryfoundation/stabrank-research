---
id: S3624
aliases: [S3624]
kind: theorem
title: Ambient slicing inequality - per-atom thresholds, residual atoms, Ov_(mu_0+1), all as Hilbert functions
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S2343, S3621, S3622, S3623]
assumes: []
concludes: []
related: [S3262, S3263, S3272, S3000, S2941, S2942, S3276]
proofs: [attacks/round35-repair/succ-01-note.md#sec-4]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [round35, ambient-subflat, slicing, hilbert-function, shifted-cutoff]
lean:
statement_sha: a118fa275e90a800
---

## Statement

Let $k\ge2$, $n\ge k$, $\mu_0\ge3$, $e_{\mathrm{sh}}\ge0$, and let $\Delta_m\ge0$ ($3\le m\le\mu_0$) be integers. Put $a_\#=\min(k,\lceil\log_2\binom nk\rceil)$ and $T_*(e)=a_\#-1+\lceil\frac k2(e+3)\rceil$. For an exact decomposition of $\mathbf 1_{\Lambda_k}$ with coefficients in $\mathbb Q(i)$, take the web of S3623 at cutoff $T=T_*(e_{\mathrm{sh}}+2)$, selecting level by level
$$(Q,a)\in\mathcal H_m\iff\dim A_{Q,a}>T_*(e(Q,a))+\Delta_m,\qquad e(Q,a)=\max_{l\in Q}\max\big(0,-v_\varpi(g_{l,Q,a})\big).$$
Then $\Lambda_k\setminus E\subseteq\mathrm{cl}_k(E)$ and
$$\binom nk\le h_E(k)\le|L|\,D_k(T)+\sum_{m=3}^{\mu_0}h_{\mathrm{Res}_m}(k)+h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T}}(k),$$
with $h$ the Hilbert function of a subset of $\mathbb F_2^n$. If $a_\#=k$, then moreover $y\in\mathrm{cl}_k(E\cap W_y)$ for every $y\in\Lambda_k\setminus E$, with $W_y$ as in S3621.

## Description

Successor of the elimination clauses of S3262, S3263(3), S3272(1) and the first half of S3276. An atom is removed from the residual as soon as its ambient flat $A_{Q,a}$ exceeds the threshold of the depth it actually carries, whatever the hull $F_*(Q,a)$ is. Proof: S3621 with $a=a_\#$; the exactness hypothesis is S3623; shallow and deep original pieces have depth $\le e_{\mathrm{sh}}+2$ and dimension $>T$; correction pieces are high by the selection rule. The shifts $\Delta_m$ are free, which covers S3272's shifted cutoffs; thresholds use the ceiling $T_*$, so the floor formula of S3272 does not arise.

Compared with S2942: the selection is by ambient dimension and per piece, and the top level sits on $A_{Q,a}$. Compared with S3000: levels $3$ to $\mu_0$.

Read the terms literally. They are Hilbert functions of subsets of $\mathbb F_2^n$, and off-layer points count. An in-layer count may not be substituted (S3627).

The per-piece refinement saves exactly $k$ dimensions against the uniform threshold $T_*(e_{\mathrm{sh}}+4)$ of S2941 at $\mu_0=4$: a constant factor in $D_k$, never an exponent.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 4, Theorem 4.1.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of S3272(1) and of the elimination clauses of S3262, S3263.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Correct. S3621 at $a=a_\#$ with S3623 exactness; every piece clears its threshold, by S2343 and the selection rule; last clause is S3621(2). $T\ge k$ and $\Lambda_k\subseteq E$ checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
