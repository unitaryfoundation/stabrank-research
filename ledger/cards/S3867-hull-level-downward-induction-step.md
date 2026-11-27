---
id: S3867
aliases: [S3867]
kind: theorem
title: hull-level downward induction step through bounded external slices
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760, S3860, S4090]
related: [S2983, S2985, S3863]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-41, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round37-referee/referee-R12.md]
superseded_by:
tags: [project-b, downward-induction, reed-muller]
statement_sha: 05f32aaf5de97ba4
---

## Statement

In the setting of [[S3760]], with $M$ the number of pieces, let $\emptyset\ne T\subseteq H$, let $F\subseteq A_T$ be an affine flat of dimension $d$, let $D\ge0$ be an integer with $|\mathrm{supp}(P_T^{\ne0}|_F)|\ge2^{d-D}$, and let $d_{\mathrm{up}}\ge T_*$ be an integer such that $\dim(F\cap A_{l'})\le d_{\mathrm{up}}$ for every $l'\in H\setminus T$ that meets $(F\setminus\Lambda_k)\setminus U_{\le T_*}$. Then
$$d\ \le\ \max\bigl(d_{\mathrm{up}}+D+\lceil\log_2M\rceil+2,\ d_0^*(D+2,k)\bigr).$$

## Description

Route 35 Theorem 4.1(3), first bullet, as a single step. It is what S2983(3) should have said. Iterating gives the route's cutoffs: $d_{\mathrm{cut}}^*(\mu_0+1):=T_*$, $d_{\mathrm{cut}}^*(m):=\max(d_{\mathrm{cut}}^*(m+1)+D_{\max}^*(m)+\lceil\log_2M\rceil+2,\ d_0^*(D_{\max}^*(m)+2,k))$, with $d_{\mathrm{up}}=d_{\mathrm{cut}}^*(|T|+1)$ and $D=D_{\max}^*(|T|)$ an admissible exponent for the regime (S3764, S3765, S3767, S3768, S3770, S3772). There is no claim about all cells at once: the hypothesis on external slices is per cell.

Repair of the route's proof. The route says every point of $\mathrm{supp}(P_T^{\ne0}|_F)\setminus(F\cap\Omega_T^\circ)$ lies in $F\cap U_{\le T_*}$ or in a flat $l'$ meeting $(F\setminus\Lambda_k)\setminus U_{\le T_*}$. An in-layer point of a deeper cell need not. It is counted in $|F\cap\Lambda_k|$ instead, and the route's final count $\frac14+\frac18$ already allows that.

Proof. Suppose $d$ exceeds both terms. By [[S3860]], $D_k(d)<2^{d-D-2}$. By [[S2621]](1), a support point outside $\Lambda_k\cup U_{\le T_*}$ lies off $C_T^H$, so in some $A_{l'}$, $l'\in H\setminus T$, and that $l'$ meets $(F\setminus\Lambda_k)\setminus U_{\le T_*}$. Hence the support has size at most $|F\cap\Lambda_k|+|L|2^{T_*}+|H\setminus T|2^{d_{\mathrm{up}}}\le D_k(d)+M2^{d_{\mathrm{up}}}<2^{d-D-2}+2^{d-D-3}<2^{d-D}$, using [[S2420]](1) and $d\ge d_{\mathrm{up}}+D+\lceil\log_2M\rceil+3$. Contradiction.

## Evidence

W2-E-note section 3. Route 35 Theorem 4.1(3), proof lines 266-268.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of the proved part of S2983(3).
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1), which stands; re-pointed to S4090.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R12.md`): Correct. Off-layer support off $U_{\le T_*}$ lies in a starred flat; the count $D_k(d)+M2^{d_{\mathrm{up}}}<2^{d-D}$ holds under both negated bounds, using $d_{\mathrm{up}}\ge T_*$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
