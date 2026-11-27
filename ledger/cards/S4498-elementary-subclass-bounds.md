---
id: S4498
aliases: [S4498]
kind: theorem
title: elementary subclass bounds for delta_0 - class count, total spectral rank, product phases (4/3)^n, one nontrivial class at most 2 12^(n/4), and sup-norm sampling
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4391, S4490, S4491]
assumes: []
concludes: []
related: [S4494, S4492, S4499]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T10.md]
superseded_by:
tags: [full-support, subclass, trade-off, barrier, round39]
lean:
statement_sha: c4e457b2fc0cf612
---

## Statement

Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$ with distinct normalised phases and classes as in [[S4490]]. Let $K$ be the number of distinct classes, and $\ell$ the dimension of the span of the $u$ with $\chi_u=\phi_j\bar\phi_{j'}$, over pairs of terms of the same class.

1. $K\log_2(2s)>n$.
2. $n-\ell\le4\sqrt{K\log_2(2K)}$.
3. Let $a(n)$ be the least size of a set of phases $\prod_k\omega_k^{x_k}$, $\omega\in\mu_4^n$, whose span contains $\delta_0$ on $\mathbb F_2^n$, with $a(0)=1$. Then $a(n)\ge\lceil\frac43a(n-1)\rceil$, so $a(n)\ge(4/3)^n$, and $a(n)\le4^{\lceil n/3\rceil}$.
4. For $n=2c$ and $\tau(y,z)=(-1)^{y\cdot z}$ on $\mathbb F_2^c\times\mathbb F_2^c$, $\delta_0$ has a decomposition with all classes in $\{0,B_\tau\}$ and $s\le2^{c+1}3^{\lfloor c/2\rfloor}\le2\cdot12^{n/4}$.
5. If $f=\sum_jc_j\phi_j$ on $\mathbb F_2^n$, $\Lambda=\sum_j|c_j|>0$, $\epsilon\in(0,1]$, and $t\ge4\Lambda^2(n+2)/\epsilon^2$, then there are $j_1,\dots,j_t$ with $\|f-\frac\Lambda t\sum_{a\le t}\frac{c_{j_a}}{|c_{j_a}|}\phi_{j_a}\|_\infty\le\epsilon$.

## Description

Clause 1: the affine span of the classes has dimension at most $K-1$; use [[S4491]]. Clause 2: on $V=L^\perp$ all terms of one class coincide, so $\delta_0|_V$ has at most $K$ terms; use the last clause of [[S4391]]. Compare [[S4494]], which replaces the total rank by the largest rank in one class at the cost of the form.

Clause 3: group terms by $\omega_n=r$, with sums $G_r$; then $\sum_rG_r=\delta_0'$ and $\sum_rrG_r=0$. So $r_0\sum_rG_r-\sum_rrG_r=r_0\delta_0'$ eliminates the smallest group. By Alon-Furedi a nonzero multilinear polynomial is nonzero on at least $3^n$ points of $\mu_4^n$, so no single functional does better. Values $a(1)=2$, $a(2)=3$, $a(3)=4$ are exact. Here $\mathrm{iso}=0$ can hold, so this is outside [[S4491]].

Clause 4: $h=\sum_{|S|\le c/2}(-2)^{|S|}\prod_{i\in S}y_iz_i$ agrees with $\tau$ where $|y\wedge z|\le c/2$. Apply the Walsh transform to $1=\tau h+\tau(\tau-h)$, with $\mathcal W\tau=2^c\tau$. So for span dimension $m=1$ the optimum lies between $2^{n/2}$ ([[S4491]]) and $2^{0.8963n+1}$, and the value $2^{n-m}$ of a tower block with characters is not the truth. The question is a Fourier-sparse rigidity of the Hadamard matrix.

Clause 5 is Hoeffding. With the tower or [[S4492]], $\Lambda=1$: $\delta_0$ is within $\frac13$ in sup norm of an average of $36(n+2)$ phases. So for bounded coefficient norm, item (d) of the line, no method tolerating that error proves more than $O(n)$. Any use of a coefficient bound must be exact.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Sections 8 and 9 (Propositions 8.1, 8.2, 8.3, 9.1).

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T10.md`): Minor. Clauses 1, 2, 4, 5 correct. Clause 3: proof eliminates the smallest group, leaving at least $\frac34$ of the terms. Take $r_0$ maximising $|A_r|$; same identity, and the sealed bound follows. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
