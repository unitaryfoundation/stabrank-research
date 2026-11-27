---
id: S3865
aliases: [S3865]
kind: theorem
title: hull-level Kraft inequality for external high flats, with a partner of bounded codimension
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760, S4156]
related: [S2983, S3863]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-41, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round37-referee/referee-R12.md]
superseded_by:
tags: [project-b, kraft-inequality, affine-hull]
statement_sha: 9b7f21a885f54626
---

## Statement

In the setting of [[S3760]], let $T$ be active, $\emptyset\ne E\subseteq\Omega_T^\circ$, $F:=\mathrm{aff}_{\mathbb F_2}(E)$, $d:=\dim F$, and let $D\ge0$ be an integer with $|\mathrm{supp}(P_T^{\ne0}|_F)|\ge2^{d-D}$. Put $\mathcal I:=\{l'\in H\setminus T:F\cap A_{l'}\ne\emptyset\}$ and $\mathcal K_H(F):=\sum_{l'\in\mathcal I}2^{-\mathrm{codim}_F(F\cap A_{l'})}$. Then
$$\mathcal K_H(F)\ \ge\ \frac{|F\cap U_T^H|}{2^d}\ \ge\ 2^{-D}-\frac{|F\cap\Omega_T^\circ|+|F\cap U_{\le T_*}|}{2^d}.$$
If moreover $|F\cap\Omega_T^\circ|+|F\cap U_{\le T_*}|\le2^{d-D-1}$, there is $l'\in\mathcal I$ with
$$2\ \le\ \mathrm{codim}_F(F\cap A_{l'})\ \le\ D+\lceil\log_2|H\setminus T|\rceil+1.$$

## Description

Successor of S2983(1). The sealed clause assumes "all proper deeper cells pruned (so $F\cap U_{\le T_*}=\emptyset$)". Read as pruning of deeper cells this contradicts the conclusion $\mathcal K_H(F)>0$; only $F\cap U_{\le T_*}=\emptyset$ is meant (R11). Here the term $|F\cap U_{\le T_*}|$ stays in the inequality, so the card contains both the sealed clause (take $F\cap U_{\le T_*}=\emptyset$; then $\mathcal K_H(F)>0$ for $d\ge d_0^*(D,k)$ by S3860 and [[S2420]](1)) and route Theorem 4.1(1) (with $|F\cap U_{\le T_*}|\le|L|2^{T_*}\le\frac142^{d-D}$ and $D_k(d)<\frac142^{d-D}$ the first inequality gives $|F\cap U_T^H|>\frac122^{d-D}$).

The route's parenthetical alternative hypothesis "$d\ge T_*+d_0^*(D_T(F),k)+\lceil\log_2(2|L|)\rceil$ with no side condition" is not proved with the route's conclusion: S3862 gives $2^{d-d_0}$ in place of $2^{d-D}$. It is not stated.

Proof. A support point of $P_T^{\ne0}|_F$ off $U_{\le T_*}\cup U_T^H$ lies in $\Omega_T^\circ$ by [[S2621]](1). So $|F\cap U_T^H|\ge2^{d-D}-|F\cap\Omega_T^\circ|-|F\cap U_{\le T_*}|$, and $|F\cap U_T^H|\le\sum_{l'\in\mathcal I}|F\cap A_{l'}|=2^d\mathcal K_H(F)$. For the partner: $\mathcal K_H(F)\ge2^{-D-1}>0$, so $\mathcal I\ne\emptyset$, and some term is $\ge2^{-D-1}/|H\setminus T|$. The lower bound $2$ is [[S2842]](2).

## Evidence

W2-E-note section 3. Route 35 Theorem 4.1(1), proof line 262.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2983(1).
- 2026-10-30 Lower bound $2$ on the codimension is S4156(2); attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R12.md`): Correct. Support containment from S2621(1) plus the union bound give the display; pigeonhole on $\mathcal I$ gives the upper codimension bound; S4156(2) gives $\ge2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
