---
id: S3862
aliases: [S3862]
kind: theorem
title: point-anchored Grassmannian escape bound on a flat through an in-layer cell point
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S2621, S2780, S3760, S3860, S4090]
related: [S2980, S3863]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-11]
referees: [attacks/round37-referee/referee-R12.md]
superseded_by:
tags: [project-b, grassmannian, reed-muller, escape]
statement_sha: ffa96e6b21c8b20a
---

## Statement

In the setting of [[S3760]], let $T$ be active, let $F\subseteq A_T$ be an affine flat of dimension $d$ with $F\cap\Omega_T^\circ\ne\emptyset$, let $D\ge\deg_{\mathbb F_2}(P_T^{\ne0}|_F)$ be an integer, and put $d_0:=d_0^*(D,k)$ ([[S3860]]) and $B:=F\cap(U_{\le T_*}\cup U_T^H)$. If $d\ge d_0$, then
$$|B|\ \ge\ \max\Bigl(2^{d-D}-|F\cap\Omega_T^\circ|,\ \Bigl\lceil\frac{2^d-1}{2^{d_0}-1}\Bigr\rceil\Bigr)\ \ge\ 1.$$

## Description

Route 35 Theorem 1.1(3)(a), for any integer $D$ above the degree, so that a regime bound such as $D=2$ can be used directly. Successor of S2980(3). The sealed $U_{\le T_*}=A_T\cap\bigcup_{l\in L\setminus T}A_l$ and $U_T^H$ agree with this $B$ on $F$; the setting is what changes.

The route's aside "$D_T(F)\le D_T^*$" holds only for $F\subseteq F_*(T)$, so it is not stated.

Proof. Fix $x_0\in F\cap\Omega_T^\circ$; then $x_0\notin B$. First term: a support point of $P_T^{\ne0}|_F$ off $B$ lies in $F\cap\Omega_T^\circ$ by [[S2621]](1), and $P_T^{\ne0}(x_0)=1$, so [[S2620]](3) gives $|B|+|F\cap\Omega_T^\circ|\ge2^{d-D}$. Second term: suppose $|B|<(2^d-1)/(2^{d_0}-1)$. If $d>d_0$, [[S2780]](3) gives a $d_0$-flat $W\ni x_0$ in $F\setminus B$. If $d=d_0$ then $B=\emptyset$; take $W=F$ (this case is outside S2780, noted by R11). On $W$, $P_T^{\ne0}=\mathbf 1_{\Lambda_k}$ and $P_T^{\ne0}(x_0)=1$, so $2^{d_0-D}\le|W\cap\Lambda_k|\le D_k(d_0)$ by [[S2620]](3) and [[S2420]](1), against the definition of $d_0$.

With $F\cap U_{\le T_*}=\emptyset$ the set $B$ is $F\cap\mathrm{Ov}_{|T|+1}(H)$. That is the repaired tail of S2985(2) and S2985(3)(b): forced overlap points need the hypothesis $F\cap U_{\le T_*}=\emptyset$, which the sealed text omits (R11's example: $\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_k}\mathbf 1_{\{x\}}$).

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 1.1, proof line 109. `scripts/r31_35_codim2_hull_kraft_check.py` does not test this bound.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2980(3).
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1), which stands; re-pointed to S4090.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R12.md`): Correct. Support off $B$ lies in $\Omega_T^\circ$; Reed-Muller gives the first term; S2780(3) or $W=F$ at $d=d_0$ gives a clean $d_0$-flat, contradicting the definition of $d_0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
