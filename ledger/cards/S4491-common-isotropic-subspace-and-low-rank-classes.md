---
id: S4491
aliases: [S4491]
kind: theorem
title: classes within rank distance rho of an m-dimensional affine space force s >= 2^(iso(U) - rho) >= 2^(floor(n/(m+1)) - rho), and the half-rank form tight on the tower
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4490]
assumes: []
concludes: []
related: [S2107, S4492, S4499]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T09.md]
superseded_by:
tags: [full-support, isotropic, rank-distance, subclass, round39]
lean:
statement_sha: dc8fdc6dc5908096
---

## Statement

For $U\le\mathrm{Sym}_n(\mathbb F_2)$ let $\mathrm{iso}(U)$ be the largest dimension of a subspace $Z\le\mathbb F_2^n$ with $x^TCy=0$ for all $x,y\in Z$ and $C\in U$. If $\dim U=m$, then $\mathrm{iso}(U)\ge\lfloor n/(m+1)\rfloor$, and for every spanning set $C_1,\dots,C_t$ of $U$, $\mathrm{iso}(U)\ge n-\sum_{b\le t}\lceil\mathrm{rk}(C_b)/2\rceil$.

Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$ with classes $B_j$ as in [[S4490]], let $B_0\in\mathrm{Sym}_n(\mathbb F_2)$, and suppose every $B_j$ is within rank distance $\rho$ of $B_0+U$. Then
$$s\ge2^{\mathrm{iso}(U)-\rho}\ge2^{\lfloor n/(m+1)\rfloor-\rho}.$$

## Description

This covers items (a) and (c) of the line at once. With $\rho=0$: if the classes have affine span of dimension $m$ then $s\ge2^{\lfloor n/(m+1)\rfloor}$. With $m=0$: all classes within rank distance $\rho$ of one form gives $s\ge2^{n-\rho}$.

Proof. On a common totally isotropic $Z$ of $U$ the rank of $B_j+B_0$ is at most $\rho$, so [[S4490]](1) gives $s2^\rho\ge2^{\dim Z}$. The lower bounds on $\mathrm{iso}$: a symmetric form of rank $\rho$ on $W$ has a totally isotropic subspace of dimension at least $\dim W-\lceil\rho/2\rceil$ (induct on the nondegenerate part, using that $x\mapsto x^TCx$ is linear), and chain over the $C_b$. For the first bound, work in $\{x:x^TC_bx=0\ \forall b\}$, of codimension at most $m$, and add vectors greedily, each step adding at most $m$ linear conditions.

Sharpness. $m=0$, $\rho=0$: $s=2^n$. Tower on $n=2c$ bits, $U$ spanned by $c$ hyperbolic blocks: the half-rank form gives $\log_2s\ge c$, exact, while $\lfloor n/(m+1)\rfloor=1$. Norm form [[S4492]]: $\mathrm{iso}=c$, exact. Not sharp for fixed $m$: at $m=1$, $n=2c$ the optimum lies between $2^{n/2}$ and $2\cdot12^{n/4}$ ([[S4498]]). The theorem is void on diagonal classes, where $\mathrm{iso}=0$ can hold, and [[S4498]] has a separate bound there.

For $s<n^3$: $m\ge n/(3\log_2n+1)-1$. A decomposition of depth at most $2\lceil\log_2s\rceil$ would have $\mathrm{iso}(U)\le\lceil\log_2s\rceil$ through [[S4490]](3). This theorem proves that inequality unconditionally.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Section 3 (Lemmas 3.1, 3.2, Theorem 3.3).

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T09.md`): Correct. Both iso bounds rederived, including $n\ge(m+1)d$; on isotropic $Z$ the forms $B_j+B_0$ and $B_j+C_j$ coincide, so S4490(1) gives $s2^\rho\ge2^{\mathrm{iso}(U)}$. Tower, $m=0$, $n=3$ tests hold. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
